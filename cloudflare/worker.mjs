// Stateless Streamable HTTP MCP server. No private scripts, shell or arbitrary URLs.
const base = 'https://api.github.com/repos/rodnie-x/kuya-rod-setup/actions'
const legacy = base + '/workflows/preview.yml'
const demo = {"seconds":6,"shots":[[0,"R","wide","point","Bert, tingnan mo|’yung gulong."],[3,"B","pair","ask","Saan ba papunta|’yung tubig?"]]}
const schema = (properties={}) => ({type:'object',properties,required:Object.keys(properties),additionalProperties:false})
const styles = ['sunlight_25d','classic_3d']
const styledSchema = (properties={}) => {
  const spec=schema(properties)
  spec.properties.style={type:'string',enum:styles,default:styles[0]}
  return spec
}
const tools = [
  {name:'preview_4k60',description:'Only on explicit 4K request. Run one public 6s vertical 2160x3840 opening. No uploads or story inputs. Optional fps of 60 (smooth 60 with motion blur), 90 or 120 (interpolated from 60). Use render_status.',inputSchema:{type:'object',properties:{fps:{type:'integer',enum:[60,90,120]}},additionalProperties:false}},
  {name:'enhanced_preview',description:'Default Kuya Rod opening. Submit the fixed public 6s 720x1280 sample once on request. No source upload, private inputs or credentials. Track via render_status.',inputSchema:schema()},
  {name:'list_styles',description:'List bridge styles for both actors without rendering.',inputSchema:schema()},
  {name:'bridge_test',description:'Run one public six-second generic bridge demo, 320x568, 20 fps. No private inputs.',inputSchema:styledSchema()},
  {name:'render_status',description:'Check the returned ticket. Poll every 20 seconds. Do not re-submit.',inputSchema:schema({ticket:{type:'string',pattern:'^(kr-|uhd-)?[a-f0-9]{16}$'}})},
  {name:'public_render',description:'Only with explicit user approval for public release of the exact plan. No private scripts. 6 or 90–120 seconds. Each shot is [whole second starting at zero,R/B/N,wide/pair/rod/bert/wheel/lamp/feet/drive/coffee,ask/point/idle/shrug/search/fit/test/fix/light/aim/find/pour/offer/sip,caption]. Split short phrases with |.',inputSchema:styledSchema({approved_public:{type:'boolean'},plan:schema({seconds:{type:'integer'},shots:{type:'array',items:{type:'array'},maxItems:60}})})}
]
function valid(p){
  if(!p || Object.keys(p).sort().join()!=='seconds,shots'||!Number.isInteger(p.seconds)||!(p.seconds===6||p.seconds>=90&&p.seconds<=120))return false
  return Array.isArray(p.shots)&&p.shots.length>0&&p.shots.length<=60&&p.shots.every((r,i)=>{
    if(!Array.isArray(r)||r.length!==5)return false
    const [t,w,c,a,l]=r
    return Number.isInteger(t)&&(i?t>p.shots[i-1][0]:t===0)&&t<p.seconds&&['R','B','N'].includes(w)
      &&'wide pair rod bert wheel lamp feet drive coffee'.split(' ').includes(c)
      &&'ask point idle shrug search fit test fix light aim find pour offer sip'.split(' ').includes(a)
      &&typeof l==='string'&&l.length<=180&&!/[\x00-\x1f]/.test(l)&&l.split('|').every(x=>x.trim()&&x.length<=32)
  })
}
async function call(env,name,args){
  async function gh(url,data){
    const response=await fetch(url,{method:data?'POST':'GET',redirect:'error',
      headers:{Authorization:'Bearer '+env.GH_RENDER_TOKEN,'User-Agent':'Kuya-Rod-Bridge','Content-Type':'application/json'},
      body:data?JSON.stringify(data):undefined})
    if(!response.ok)throw Error('GitHub '+response.status)
    return data?null:response.json()
  }
  if(name==='list_styles' && !Object.keys(args).length)
    return {default:styles[0],styles}
  const enhanced=name==='enhanced_preview'||(name==='render_status'&&typeof args.ticket==='string'&&args.ticket.startsWith('kr-'))
  const uhd=name==='preview_4k60'||(name==='render_status'&&typeof args.ticket==='string'&&args.ticket.startsWith('uhd-'))
  const workflow=uhd?base+'/workflows/4k60.yml':enhanced?base+'/workflows/enhanced.yml':legacy
  if(name==='render_status'){
    if(typeof args.ticket!=='string'||!/^(kr-|uhd-)?[0-9a-f]{16}$/.test(args.ticket))throw Error('Invalid ticket')
    const runs=await gh(workflow+'/runs?per_page=50')
    const r=runs.workflow_runs.find(x=>x.display_title==='Kuya Rod '+args.ticket)
    if(!r)return {status:'not visible in last 50 runs'}
    const result={status:r.conclusion||r.status,url:r.html_url}
    if(r.conclusion==='success'){
      const data=await gh(base+'/runs/'+r.id+'/artifacts')
      result.downloads=data.artifacts.filter(x=>!x.expired).map(x=>r.html_url+'/artifacts/'+x.id)
    }
    return result
  }
  const inputs={}
  if(enhanced||uhd){
    if(uhd && Object.hasOwn(args,'fps')){
      if(Object.keys(args).length!==1 || ![60,90,120].includes(args.fps))throw Error('Invalid 4K settings')
      inputs.fps=String(args.fps)
    }else if(Object.keys(args).length)throw Error('Unexpected opening inputs')
  }else{
    const {style=styles[0],...rest}=args
    if(!styles.includes(style))throw Error('Invalid style. Choose '+styles.join(' or '))
    if(name==='public_render' && Object.hasOwn(args.plan??{},'style'))
      throw Error('Invalid style placement. Pass style beside plan')
    const source=name==='bridge_test'&&!Object.keys(rest).length?demo:
      name==='public_render'&&args.approved_public===true&&valid(args.plan)?args.plan:null
    if(!source)throw Error('Invalid or unapproved request')
    const plan=style===styles[0]?source:{...source,style}
    inputs.plan=JSON.stringify(plan)
  }
  const runs=await gh(workflow+'/runs?per_page=10')
  if(runs.workflow_runs.some(x=>x.status!=='completed'||Date.now()-Date.parse(x.created_at)<60000))
    throw Error('Busy or cooling down. Check existing runs.')
  const ticket=(uhd?"uhd-":enhanced?"kr-":"")+crypto.randomUUID().replaceAll('-','').slice(0,16)
  await gh(workflow+'/dispatches',{ref:'main',inputs:{ticket,...inputs}})
  return {status:'submitted',ticket}
}
export default {
 async fetch(req,env){
  const path=new URL(req.url).pathname
  if(path==='/health')return Response.json({ready:!!(env.GH_RENDER_TOKEN&&env.BRIDGE_KEY?.length>=32)})
  if(path!=='/mcp')return new Response(null,{status:404})
  if(req.method!=='POST')return new Response(null,{status:405,headers:{Allow:'POST'}})
  if(!env.GH_RENDER_TOKEN||!(env.BRIDGE_KEY?.length>=32))return new Response(null,{status:503})
  if(req.headers.get('X-Bridge-Key')!==env.BRIDGE_KEY&&req.headers.get('Authorization')!=='Bearer '+env.BRIDGE_KEY)return new Response(null,{status:401})
  if(!req.headers.get('content-type')?.includes('application/json'))return new Response(null,{status:415})
  if(+req.headers.get('content-length')>60000)return new Response(null,{status:413})
  const msg=await req.json().catch(()=>null)
  const reply=(payload)=>Response.json({jsonrpc:'2.0',id:msg?.id??null,...payload})
  if(msg?.jsonrpc!=='2.0')return reply({error:{code:-32600,message:'Invalid request'}})
  if(msg.id==null)return new Response(null,{status:202})
  const {method,params={}}=msg
  const ok=result=>reply({result})
  if(method==='initialize')return ok({protocolVersion:['2025-03-26','2025-06-18','2025-11-25'].includes(params.protocolVersion)?params.protocolVersion:'2025-06-18',capabilities:{tools:{}},serverInfo:{name:'kuya-rod',version:'1.1.0'}})
  if(method==='ping')return ok({})
  if(method==='tools/list')return ok({tools})
  if(method!=='tools/call')return reply({error:{code:-32601,message:'Unknown method'}})
  try{
    const result=await call(env,params.name,params.arguments||{})
    return ok({content:[{type:'text',text:JSON.stringify(result)}]})
  }catch(e){
    return ok({isError:true,content:[{type:'text',text:/^(GitHub \d+|Invalid |Busy )/.test(e.message)?e.message:'Check existing runs before retrying.'}]})
  }
 }
}
