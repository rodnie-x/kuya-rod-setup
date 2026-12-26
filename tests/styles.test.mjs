import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import worker from '../cloudflare/worker.mjs'
const plan=JSON.parse(readFileSync(new URL('../barangay/bridge.json',import.meta.url)))
const styles=['sunlight_25d','classic_3d']
const env={BRIDGE_KEY:'x'.repeat(40),GH_RENDER_TOKEN:'mock'}
const calls=[]
globalThis.fetch=async (url,opts)=>{
  calls.push(opts)
  return Response.json({workflow_runs:[]})
}
function request(params,headers={'X-Bridge-Key':env.BRIDGE_KEY},config=env){
  return worker.fetch(new Request('https://example.invalid/mcp',{
    method:'POST',headers:{...headers,'Content-Type':'application/json'},
    body:JSON.stringify({jsonrpc:'2.0',id:1,method:params?'tools/call':'tools/list',params})
  }),config)
}
async function call(name,args={}){
  return (await (await request({name,arguments:args})).json()).result
}
test('auth and discovery',async ()=>{
  assert.equal((await request(null,{})).status,401)
  assert.equal((await request(null,{},{})).status,503)
  const {result}=await (await request(null,{Authorization:'Bearer '+env.BRIDGE_KEY})).json()
  assert.ok(result.tools.some(t=>t.name==='render_status'))
  for(const name of ['bridge_test','public_render']){
    const schema=result.tools.find(t=>t.name===name).inputSchema
    assert.deepEqual(schema.properties.style.enum,styles)
    assert.ok(!schema.required.includes('style'))
  }
  assert.deepEqual(JSON.parse((await call('list_styles')).content[0].text),{default:styles[0],styles})
  assert.equal(calls.length,0)
})
test('reject before dispatch',async ()=>{
  for(const style of [false,null,1,[],{},'','other']){
    const r=await call('bridge_test',{style})
    assert.ok(r.isError)
    assert.match(r.content[0].text,/Invalid style/)
  }
  assert.ok((await call('public_render',{plan})).isError)
  assert.ok((await call('public_render',{approved_public:true,plan:{...plan,style:styles[1]}})).isError)
  assert.equal(calls.length,0)
})
test('plans preserve default and carry Classic',async ()=>{
  for(const name of ['bridge_test','public_render']){
    for(const args of [{},{style:styles[0]},{style:styles[1]}]){
      const r=await call(name,name==='bridge_test'?args:{...args,approved_public:true,plan})
      assert.equal(JSON.parse(r.content[0].text).status,'submitted')
      const inputs=JSON.parse(calls.at(-1).body).inputs
      assert.deepEqual(JSON.parse(inputs.plan),args.style===styles[1]?{...plan,...args}:plan)
    }
  }
})

test('enhanced opening dispatch and status stay separate from legacy',async t=>{
  const requests=[]
  let ticket
  t.mock.method(globalThis,'fetch',async(url,opts)=>{
    requests.push(url)
    if(opts.method==='POST'){
      const data=JSON.parse(opts.body)
      ticket=data.inputs.ticket
      assert.match(ticket,/^kr-[a-f0-9]{16}$/)
      assert.deepEqual(data,{ref:'main',inputs:{ticket}})
      return new Response(null,{status:204})
    }
    if(url.endsWith('/artifacts'))return Response.json({artifacts:[{id:7},{id:8,expired:true}]})
    return Response.json({workflow_runs:ticket?[{display_title:'Kuya Rod '+ticket,id:42,html_url:'https://example.org/run',conclusion:'success'}]:[]})
  })
  assert.ok((await call('enhanced_preview',{plan})).isError)
  assert.equal(requests.length,0)
  const result=JSON.parse((await call('enhanced_preview')).content[0].text)
  assert.equal(result.ticket,ticket)
  const status=JSON.parse((await call('render_status',{ticket})).content[0].text)
  assert.deepEqual(status.downloads,['https://example.org/run/artifacts/7'])
  assert.equal(requests.length,4)
  for(const url of requests.slice(0,3))assert.match(url,/enhanced\.yml/)
  await call('render_status',{ticket:'1234567890abcdef'})
  assert.match(requests.at(-1),/preview\.yml/)
})

test('4K dispatch and polling use the dedicated workflow',async t=>{
  const urls=[]
  let ticket
  t.mock.method(globalThis,'fetch',async(url,opts)=>{
    urls.push(url)
    if(opts.method==='POST'){
      const data=JSON.parse(opts.body)
      ticket=data.inputs.ticket
      assert.match(ticket,/^uhd-[0-9a-f]{16}$/)
      assert.deepEqual(data,{ref:'main',inputs:{ticket}})
      return new Response(null,{status:204})
    }
    return Response.json({workflow_runs:ticket?[{display_title:'Kuya Rod '+ticket,status:'queued'}]:[]})
  })
  assert.ok((await call('preview_4k60',{plan})).isError)
  assert.equal(urls.length,0)
  assert.equal(JSON.parse((await call('preview_4k60')).content[0].text).status,'submitted')
  assert.equal(JSON.parse((await call('render_status',{ticket})).content[0].text).status,'queued')
  assert.equal(urls.length,3)
  for(const url of urls)assert.match(url,/workflows\/4k60\.yml/)
})

test('4K frame rate selection accepts only supported numeric values',async t=>{
  const sent=[]
  t.mock.method(globalThis,'fetch',async(url,opts)=>{
    if(opts.method==='POST'){
      sent.push(JSON.parse(opts.body).inputs.fps)
      return new Response(null,{status:204})
    }
    return Response.json({workflow_runs:[]})
  })
  for(const fps of [0,24,119,121,'120',null]){
    assert.ok((await call('preview_4k60',{fps})).isError)
  }
  for(const fps of [60,90,120]){
    assert.equal(JSON.parse((await call('preview_4k60',{fps})).content[0].text).status,'submitted')
  }
  assert.deepEqual(sent,['60','90','120'])
})
