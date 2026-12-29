// Synthetic paths only. Run after loading the preset in a Three.js scene.
function checkWalk(){
 const actors=[['R',1.70],['D',1.75],['L',1.18],['guest',1.57]].map(([id,height])=>{
  const actor=walkingActor(id,height,65,420,()=>({map:null}))
  const shoes=actor.p.children.filter(o=>o.isGroup&&o.children.length===1&&o.children[0].geometry===sphere)
  if(shoes.length!==2)throw Error('Shoe rig changed')
  return {id,actor,shoes}
 })
 function sample(t){
  now=t
  actors.forEach(({actor},j)=>actor.move(-1+1.4*e(.3,2,t),j*.65,'kind',0))
  bantay(0,-2+1.2*e(.3,2,t),0,0,0,0,0,e(2.3,3,t))
  scene.updateMatrixWorld(true)
 }
 const report=[]
 for(const fps of [20,60]){
  const end=4*fps
  plan(0,end,sample,fps)
  let maxShift=0,samples=0
  const prev=new Map(),swings=new Set()
  function check(id,index,side,foot){
   let g=steps[id][index]
   if(!g)return
   const position=foot.getWorldPosition(V()),last=prev.get(foot)
   if(g.swing===side){if(g.v>.1&&g.v<.9)swings.add(id+side)}
   else if(last&&last.n===g.index&&last.i===index-1){
    samples++
    maxShift=Math.max(maxShift,Math.hypot(position.x-last.p.x,position.z-last.p.z))
   }
   prev.set(foot,{i:index,n:g.index,p:position})
  }
  for(let i=0;i<end;i++){
   sample(i/fps)
   for(const {id,shoes} of actors)shoes.forEach((foot,side)=>check(id,i,side,foot))
   for(const q of paws)check('B',i,q.d*(q.back?-1:1)>0?1:0,q.leg.children[1])
  }
  if(swings.size!==10||samples<20||maxShift>.001)throw Error(JSON.stringify({fps,maxShift,samples,swings:[...swings]}))
  report.push({fps,samples,maxShift})
 }
 return report
}
