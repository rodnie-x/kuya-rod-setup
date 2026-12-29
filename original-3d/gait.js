// Measure each uninterrupted path first, then plan alternating contacts in world space.
const paths=Object.create(null),steps=Object.create(null),ranges=[];
let gaitFPS=20;
function gaitIndex(t){return Math.round(t*gaitFPS)}
let measuring=false;
function remember(id,i,x,z,h,yaw=0,lie=0,sit=0){
 if(measuring)(paths[id]??=[])[i]={x,z,h,yaw,lie,sit}
}
function plan(start,end,draw=shot,fps=20){
 if(!(fps>0&&end>start))throw Error('Invalid walking interval')
 gaitFPS=fps
 for(const store of [paths,steps])for(const id of Object.keys(store))delete store[id]
 ranges.length=0
 measuring=true
 try{for(let i=start;i<end;i++)draw(i/fps)}finally{measuring=false}
 for(const [id,path] of Object.entries(paths)){
  steps[id]=[]
  for(let i=start;i<end-1;i++){
   let j=i,arc=[0]
   while(path[j]&&path[j+1]){
    const a=path[j],b=path[j+1],d=Math.hypot(b.x-a.x,b.z-a.z,.24*(b.yaw-a.yaw),.13*(b.lie-a.lie))
    if(d<1e-7||d>Math.max(.46,9.2/fps))break
    arc.push(arc.at(-1)+d);j++
   }
   if(j===i)continue
   const total=arc.at(-1),doggy=id==='B',h=path[i].h
   const count=Math.max(2,Math.ceil(total/(doggy?(total*fps/(j-i)>1.35?.21:.113):h*.143)))
   ranges.push([id,i,j,count])
   function anchor(u){
    let at=Math.min(1,Math.max(0,u/count))*total,k=1
    while(k<arc.length-1&&arc[k]<at)k++
    const f=(at-arc[k-1])/(arc[k]-arc[k-1]),p=path[i+k-1],q=path[i+k]
    return {sit:mix(p.sit,q.sit,f),lane:u>0&&u<count?1:0,x:mix(p.x,q.x,f),z:mix(p.z,q.z,f),yaw:mix(p.yaw,q.yaw,f),lie:mix(p.lie,q.lie,f)}
   }
   for(let k=i;k<=j;k++){
    let u=count*arc[k-i]/total,n=Math.min(count-1,Math.floor(u)),v=u-n
    let a=anchor(n<=1?0:n-1+.5),b=anchor(n>=count-2?count:n+1.5),support=anchor(n===0?0:n===count-1?count:n+.5)
    let amp=Math.min(1,total/(count*(doggy?.08:h*.1)))
    const gate=Math.min(1,u,count-u)
    steps[id][k]={a,b,support,index:n,swing:n%2,v,amp,gate,dir:Math.atan2(b.x-a.x,b.z-a.z)}
   }
   i=j
  }
 }
 return ranges
}
function plant(g,side,coord){
 const active=g.swing===side
 return active?coord(g.a).lerp(coord(g.b),e(0,1,g.v)):coord(g.support)
}
function gaitBody(id,i,x,z,h,sit){
 const g=steps[id]?.[i]
 if(!g)return null
 const feet=[0,1].map(j=>{
  let d=j*2-1
  let f=plant(g,j,p=>V(p.x+d*.065*h,0,p.z+d*.031*h*p.lane*(1-p.sit)+(id==="L"?.106:.18)*h*p.sit))
  f.x-=x;f.z-=z
  // Separate the two foot lanes in depth for a side view.

  f.y=h*(.023+(j===g.swing?.055*sin(PI*g.v)*g.amp:0))
  return f
 })
 let maxY=Math.min(...feet.map((p,j)=>p.y+sqrt(Math.max(0,(h*.2058)**2-(p.x-(2*j-1)*.057*h)**2-p.z**2))-.014*h))
 return {feet,maxY,g}
}
