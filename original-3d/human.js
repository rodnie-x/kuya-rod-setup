function joint(p,h,d,leg){
 let r=h*(leg?.017:.0165),len=h*(leg?.103:.194),col=0x201329
 let seg=()=>mesh(p,new T.CylinderGeometry(r,r,len,10),col)
 let upper=seg(),lower=seg(),el=ball(p,col,0,0,0,r),end=group(p)
 let cuff
 if(leg){ball(end,col,0,0,h*.025,.041*h,.023*h,.066*h).rotation.y=d*.18}
 else{
  ball(end,col,0,0,0,.036*h,.036*h,.036*h)
  ball(end,col,-.024*h,.014*h,.022*h,.016*h)
  cuff=mesh(p,new T.CylinderGeometry(.027*h,.027*h,.018*h,14),0xffaf34)
 }
 const up=V(0,1,0)
 function place(o,a,b){o.position.lerpVectors(a,b,.5);o.quaternion.setFromUnitVectors(up,b.clone().sub(a).normalize())}
 return (a,b,sit=0)=>{
  let axis=b.clone().sub(a),dist=Math.min(axis.length(),2*len-.000001);axis.normalize()
  let tip=a.clone().addScaledVector(axis,dist)
  let pole=leg?V(.07*d,.7*sit,1):V(d*.46,-.91,-.22)
  pole.addScaledVector(axis,-axis.dot(pole)).normalize()
  let mid=a.clone().lerp(tip,.5).addScaledVector(pole,Math.sqrt(Math.max(0,len*len-.25*dist*dist)))
  place(upper,a,mid);place(lower,mid,tip);el.position.copy(mid);end.position.copy(tip)
  if(cuff){cuff.quaternion.copy(lower.quaternion);cuff.position.lerpVectors(tip,mid,.225)}
  return tip
 }
}
function walkingActor(id,height,top,hem,textureAt){
 if(id==='B')throw Error('B is reserved for Bantay')
 if(!id||!(height>0&&hem>top))throw Error('Invalid actor size')

 let Ht=height,r=.805*Ht/(hem-top),p=group(scene),core=group(p)
 shadow(p,.146*Ht,.075*Ht)
 let f=mesh(core,new T.PlaneGeometry(320*r,568*r),new T.MeshBasicMaterial({alphaTest:.41,side:T.DoubleSide}),0,(hem-284)*r,0)
 const arms=[-1,1].map(d=>joint(p,Ht,d,false)),legs=[-1,1].map(d=>joint(p,Ht,d,true))
 let a={p,h:Ht,grip:[],reach:[],move(x,z,g,q,speaks=false,walk=0,flip=false,sit=0,tilt=0){
 let t=now,h=Ht,i=gaitIndex(now)
 remember(id,i,x,z,h,0,0,sit)
 let gait=gaitBody(id,i,x,z,h,sit)
 if(gait)walk=gait.g.gate*gait.g.amp
 const {map,lip=0}=textureAt(t,g,speaks)
 p.visible=true;p.position.set(x,0,z)
 f.material.map=map;f.material.color.setRGB(.93,.89,.95)
 core.rotation.z=tilt+.009*sin(t*3.12)+.013*walk*sin(t*10)+.013*lip/4
 core.position.y=h*(.195-.158*sit+.003*sin(t*3)+.007*walk*Math.abs(sin(t*10)))
 if(gait){
  const g0=gait.g
  core.position.y=Math.min(gait.maxY,h*(.195-.158*sit+.003*sin(t*3)-walk*(.012+.008*cos(2*PI*g0.v))))
  core.rotation.z=tilt+.009*sin(t*3.12)+.022*(g0.swing?1:-1)*sin(PI*g0.v)*walk
 }
 f.rotation.y=flip?PI:0
 let dir=(id==='D'?-1:1)*(flip?-1:1)
 for(let j=0;j<2;j++){
  let d=2*j-1,phase=d*sin(t*11),leg=V(h*.065*d,h*.023+.042*h*walk*Math.max(0,d*cos(t*11)),h*(.069*phase*walk+(id==="L"?.106:.18)*sit))
  if(gait)leg=gait.feet[j]
  legs[j](V(.057*d*h,core.position.y+.014*h,0),leg,sit)
  let anchor=V(d*.139*h,.327*h,.006*h).applyQuaternion(core.quaternion).add(core.position)
  let hand=V(.218*d,.191+.01*sin(t*3+d),.052-.081*phase*walk).multiplyScalar(h)
  if(d===dir){
   let pt=({offer:[.288,.48,.15],stop:[.292,.64,.172],point:[.39,.537,.124],chest:[.067,.40,.141],kind:[.26,.325,.12]})[g]
   if(pt)hand.lerp(V(pt[0]*d,pt[1]+.014*sin(6*t),pt[2]).multiplyScalar(h),q)
  }
  if(gait){
    const stride=gait.feet[j]
    hand.x-=.52*(stride.x-d*h*.065)
    hand.z=.052*h-.48*(stride.z-.18*h*sit)
  }
  hand.y-=.136*h*sit;hand.z+=.096*h*sit
  a.reach[j]=(target,w=1)=>{
    let tip=arms[j](anchor,hand.clone().lerp(target.clone().sub(p.position),w))
    a.grip[j]=tip.clone().add(p.position)
    if(w>.9999)window.err=Math.max(window.err||0,target.distanceTo(a.grip[j]))
    return a.grip[j]
  }
  a.reach[j](p.position,0)
 }
 }}
 return a
}
