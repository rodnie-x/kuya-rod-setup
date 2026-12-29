// A garden visitor. All distances in metres.
scene.background=C(0xffdda1)
scene.fog=new T.FogExp2(0xffdfa9,.081)
add(scene,new T.HemisphereLight(0xfff2df,0xb89988,1.55))
const keyLight=add(scene,new T.DirectionalLight(0xffe0ac,2.1),-3,5,3)
add(scene,new T.DirectionalLight(0xffbe66,1.7),2,2,-3)
box(scene,0x659244,0,-.09,0,30,.16,30)
for(let j=-7;j<12;j++){
 box(scene,j%2?0xd3ad81:0xdab788,0,-.026,j*.61,2.24,.05,.609)
 for(let d of [-1,1]){
  box(scene,0xb07a50,d*1.16,.022,j*.61,.08,.085,.6)
  for(let k=0;k<10;k++){
   const x=d*(1.23+rand()*.68),z=j*.61+rand()*.61,y=.08+rand()*.29
   ball(scene,[0x427845,0x356746,0x82a839][k%3],x,y*.4,z,.14,y,.15)
   if(k%3===0)ball(scene,k%2?0xff8155:0xffcf46,x,y*1.4,z,.052,.06,.05)
  }
 }
}
for(let d of [-1,1]){
 for(let j=-6;j<5;j++)box(scene,0xffedbe,d*2,.43,j*.26,.08,.89,.21)
 box(scene,0xd7bc8e,d*2,.56,-.25,.11,.1,3)
 for(let j=0;j<8;j++){
  let x=d*(2+rand()*3),z=1-j*1.26
  rod(scene,0x714a32,[x,0,z],[x*.91,3,z],.17,.09)
  for(let k=0;k<9;k++)ball(scene,[0x386747,0x669b48,0x97b343][k%3],x*.91+rand()*2-1,2.3+rand()*1.6,z+rand(),.92,.8,1)
 }
}
box(scene,0x277d79,0,1.42,-4.2,6,2.85,2)
box(scene,0x76412c,0,1.05,-3.18,.9,2.1,.09)
for(let d of [-1,1]){
 box(scene,0xffe2ad,d*1.56,1.45,-3.15,1.38,1.16,.14)
 for(let i of [-1,1])for(let j of [-1,1])box(scene,0x547b85,d*1.56+i*.31,1.45+j*.26,-3.07,.57,.47,.04)
 rod(scene,0x94452a,[d*2.62,0,-2.67],[d*2.62,2.65,-2.67],.088)
}
box(scene,0xa64331,0,2.76,-3.92,6.6,.21,3).rotation.x=.17
box(scene,0xffcf86,0,2.43,-2.43,6.65,.12,.13)
for(let d of [-1,1]){
 for(let j=0;j<23;j++){
  const x=d*(.69+rand()*1.6),z=-2.56+rand()*.48
  ball(scene,[0x225643,0x477e36,0x678f31][j%3],x,.23,z,.28,.18+rand()*.48,.32)
  ball(scene,j%2?0xffcb48:0xff7942,x,.55+rand()*.18,z+.26,.055)
 }
}
for(let j=0;j<9;j++)box(scene,0x613422,-.38+.096*j,1.05,-3.124,.012,2.05,.01)
ball(scene,0xffbc45,.34,1,-3.08,.045)
const visitor=group(scene)
const wings=[-1,1].map(d=>{
 let w=group(visitor)
 ball(w,0xff892c,d*.053,0,0,.056,.078,.009)
 ball(w,0x8b4121,d*.08,.028,.01,.014,.018,.006)
 ball(w,0xffc52c,d*.04,-.064,0,.039,.036,.008)
 return w
})
const maps={},loader=new T.TextureLoader()
function actor(id,name,top,hem){
 return walkingActor(id,DIM.standing_height[name],top,hem,(t,g,speaks)=>{
   const blink=t%3.26>3.12
   const lip=speaks?(sin(26*t)>0?4:2):0
   return {map:maps[id+(blink?'blink0':'smile'+lip)],lip}
 })
}
const kuya=actor('R','Kuya Rod',65,420)
const cameraB=[[0,0,.84,-.9,3.18,4,3],[2.85,0,.84,.7,2.97,0,3],[4.2,.24,.57,1,1.70,-6,5],[5.98,.24,.35,1.1,1.39,-8,3]]
function shot(t){
 now=t
 kuya.move(-.34,-1.18+1.82*E(0,2.85),'point',P(2.4,3.15,3.84,4.45))
 bantay(.34,-.96+1.98*E(.08,3.02),0,-.37*P(2,3,4.4,5.62),-.28*P(2,3.3,4,5.3),0,0,E(4.1,5.48),E(5.5,6))
 visitor.scale.setScalar(.68)
 visitor.position.set(.36+.125*sin(t*4)*(1-E(3,5))-.34*E(3.4,5.35),1.02+.12*sin(t*6)-.48*E(3.4,5.1),-.37+1.91*E(0,3.1))
 wings.forEach((w,i)=>w.rotation.y=(i?1:-1)*(.67+.62*sin(29*t)))
 lens(cameraB)
}
window.ready=Promise.all(Object.entries(portraits).map(async ([id,url])=>{
 const tex=await loader.loadAsync(url)
 tex.colorSpace=T.SRGBColorSpace
 maps[id]=tex
})).then(()=>{plan(0,120,shot,20);return true})
window.frameAt=i=>{
 shot(i/20)
 renderer.render(scene,camera)
 return renderer.domElement.toDataURL('image/png').split(',')[1]
}
