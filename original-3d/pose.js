// The neck, bib and skull turn about the base of the neck as one assembly.
const collar=group(body,0,.54,.18);
dog.updateMatrixWorld(true);
for(const o of [head,...body.children.filter(o=>o.isMesh).slice(2,4)])collar.attach(o);
function bendDog(t,lie,rest,walk,look,turn,fear){
 const angle=.92*lie+.06*rest;
 collar.rotation.x=angle;
 head.rotation.set(look+.032*sin(t*3)+.066*rest-angle,turn+.046*sin(t*2.19),.045*sin(3*t)+fear*.102);
 tail.rotation.x=-1.1*lie;
 // Pose the original tapered leg rings along two articulated segments.
 for(const q of paws){
  let d=q.d*(q.back?-1:1),lift=walk*.055*Math.max(0,d*cos(t*13));
  let slide=walk*.093*d*sin(t*13)+lie*(q.back?.075:.20);
  let lateral=0
  const g0=typeof steps==="undefined"?null:steps.B?.[gaitIndex(t)]
  if(g0){
   const side=d>0?1:0
   const loc=plant(g0,side,p=>V(q.x,0,q.z+.033+p.lie*(q.back?.075:.20)).multiplyScalar(S).applyAxisAngle(V(0,1,0),p.yaw).add(V(p.x,0,p.z)))
   loc.sub(dog.position).applyAxisAngle(V(0,1,0),-dog.rotation.y).divideScalar(S)
   lateral=loc.x-q.x;slide=loc.z-q.z-.033
   lift=side===g0.swing?(.075-.038*lie)*sin(PI*g0.v)*g0.amp:0
  }
  const a=V(q.x,.56+body.position.y,q.z),foot=V(q.x+lateral,.045+lift,q.z+slide);
  const axis=foot.clone().sub(a),length=axis.length();axis.normalize();
  const pole=V(q.d*.28,0,q.back?1:-1);
  pole.addScaledVector(axis,-axis.dot(pole)).normalize();
  const knee=a.clone().lerp(foot,.5).addScaledVector(pole,sqrt(Math.max(0,.26*.26-length*length/4)));
  const geo=q.leg.children[0].geometry,p=geo.attributes.position;
  for(let i=0;i<p.count;i++){
   const k=i*3,h=q.rest[k+1],u=Math.min(1,Math.max(0,(h-.045)/.515));
   const center=u<.5?foot.clone().lerp(knee,2*u):knee.clone().lerp(a,2*u-1);
   const original=V(q.rest[k]+lateral*(1-u),h+u*body.position.y+lift*(1-u),q.rest[k+2]+slide*(1-u));
   const tangent=knee.clone().sub(foot).normalize().lerp(a.clone().sub(knee).normalize(),e(.28,.72,u)).normalize();
   const ring=V(q.rest[k]-q.x,0,q.rest[k+2]-q.z-(q.back?-.04:.0)*(1-u)*u*4);
   ring.applyQuaternion(new T.Quaternion().setFromUnitVectors(V(0,1,0),tangent));
   const target=center.add(ring);target.y+=Math.max(0,h-.56);
   target.y=Math.max(.012,target.y);
   original.lerp(target,lie);p.setXYZ(i,...original.toArray());
  }
  p.needsUpdate=true;geo.computeVertexNormals();geo.computeBoundingSphere();
  for(const m of q.leg.children.slice(1)){
   if(!m.orig)m.orig=m.position.clone();
   m.position.copy(m.orig);m.position.x+=lateral;m.position.y+=lift;m.position.z+=slide;
  }
 }
}
