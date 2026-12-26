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
