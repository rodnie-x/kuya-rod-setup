let now=0,seq=0,voice=0,who='',E=(a,b)=>e(a,b,now),P=(a,b,c,d)=>E(a,b)*(1-E(c,d)),mix=(a,b,t)=>a+(b-a)*t
const ink=0x1b1121;
function shadow(p,w,d){
 let m=group(p)
 for(let i=0;i<4;i++){
 let f=mesh(m,new T.CircleGeometry(1,28),new T.MeshBasicMaterial({transparent:true,opacity:.14,color:0x1c0c28,depthWrite:false}),0,.005+i*.0005,0)
 f.scale.set(w*(1-.14*i),d*(1-.14*i),1);f.rotation.x=-PI/2}
 return m}
function beam(p,color,r){
 let m=mesh(p,new T.CylinderGeometry(r,r,1,9),color)
 return (a,b)=>{m.position.lerpVectors(a,b,.5);m.scale.y=a.distanceTo(b);m.quaternion.setFromUnitVectors(V(0,1,0),b.clone().sub(a).normalize())}}
let ds=shadow(scene,.39,.19)
for(let q of paws){let geo=q.leg.children[0].geometry;q.rest=geo.attributes.position.array.slice()}
function bantay(x,z,yaw,turn,look,fear,walk=0,lie=0,rest=0){
 let t=now
 if(typeof remember==="function")remember("B",gaitIndex(now),x,z,S,yaw,lie)
 dog.position.set(x,0,z);dog.rotation.y=yaw;ds.position.set(x,0,z);ds.rotation.y=yaw-PI/2
 body.position.y=-.289*lie+.005*sin(t*5)+fear*.008*sin(51*t)+.012*walk*Math.cos(t*24)
 tail.rotation.z=.24*sin(6*t)*(1-fear)*(1-lie);tail.rotation.x=-.42*lie
 ears.forEach((v,i)=>{v.rotation.z=(i?1:-1)*(.16+.07*sin(5*t+i)-.39*fear);v.rotation.x=.22*fear+.11*sin(t*5+i)})
 eyes.forEach(v=>v.scale.y=(1-.9*exp(-(((t+.4)%3.81-1.6)**2)/.005))*(1-.45*rest))
 mouth.scale.y=.55+.33*sin(15*t)*fear+.11*sin(t*4)-rest*.31
 tongue.scale.y=.065+.015*sin(15*t)
 bendDog(t,lie,rest,walk,look,turn,fear)
}
function track(t,keys){
 let i=0;while(i<keys.length-2&&keys[i+1][0]<t)i++
 let a=keys[i],b=keys[i+1],p=keys[Math.max(0,i-1)],n=keys[Math.min(keys.length-1,i+2)],u=Math.min(1,Math.max(0,(t-a[0])/(b[0]-a[0])))
 return a.map((v,j)=>{let delta=b[j]-v,der=(l,r)=>l*r>0?2*l*r/(l+r):0
 return v+delta*u*u*(3-2*u)+u*(1-u)*((1-u)*der(v-p[j],delta)-u*der(delta,n[j]-b[j]))})
}
function lens(keys,shake=0){
 let [,x,y,z,h,angle,el]=track(now,keys),r=h/(2*Math.tan(.335)),a=angle*PI/180,b=el*PI/180
 camera.position.set(x+r*sin(a)*cos(b),y+r*sin(b),z+r*cos(a)*cos(b))
 camera.lookAt(x+shake*.006*sin(now*73),y+shake*.008*sin(now*53),z);camera.fov=.67*180/PI;camera.aspect=320/568;camera.updateProjectionMatrix()}
