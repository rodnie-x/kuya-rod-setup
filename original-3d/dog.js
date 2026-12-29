const dog=group(scene,-.092,0,0),body=group(dog),head=group(body,0,.842,.365),ears=[],eyes=[]
dog.rotation.y=1.02;dog.scale.setScalar(S);dog.position.multiplyScalar(S)
function fur(hex){
 const el=document.createElement('canvas');el.width=el.height=512
 const ctx=el.getContext('2d',{willReadFrequently:true});ctx.fillStyle='#e0e0e0';ctx.fillRect(0,0,512,512)
 for(let i=0;i<16000;i++){
 let x=rand()*512,y=rand()*512
 ctx.strokeStyle=rand()<.52?'#faeed982':'#76452356';ctx.lineWidth=.4+rand()*.77;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+sin(y*.04)+rand()*3-1.5,y+rand()*9);ctx.stroke()}
 let map=new T.CanvasTexture(el);map.wrapS=map.wrapT=T.RepeatWrapping;map.repeat.set(2,1)
 return new T.MeshLambertMaterial({color:hex,map})
}
let brown=fur(0xc37a3c),gold=fur(0xecaa62),cream=fur(0xffe6b9),dark=fur(0x482d25),mask=fur(0x352426),black=0x21161c
function fuzz(m,N,len,hex){
 let pos=[],colors=[],base=C(hex)
 for(let i=0;i<N*.12;i++){
 let a=rand()*TAU,b=2*rand()-1,r=sqrt(1-b*b),x=r*cos(a),z=r*sin(a)
 let stretch=len*(.45+rand()*.82),tone=.45+rand()*.98
 pos.push(x*.998,b*.998,z*.998,x*(1+stretch*.51/m.scale.x),b*(1+stretch*.46/m.scale.y)-stretch/m.scale.y,z*(1+stretch*.48/m.scale.z))
 for(let k of [tone*.7,tone*1.13])colors.push(base.r*k,base.g*k,base.b*k)}
 let g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('color',new T.Float32BufferAttribute(colors,3))
 add(m,new T.LineSegments(g,new T.LineBasicMaterial({vertexColors:true,transparent:true,opacity:.36})))
}
function coat(p,c,x,y,z,w,h,d,n=2000,len=.009){let m=ball(p,c,x,y,z,w,h,d);fuzz(m,n,len,c.color);return m}
function taper(p,c,pts){
 let pos=[],ix=[],uv=[]
 for(let i=0;i<pts.length;i++){
 let [x,y,z,w,d]=pts[i]
 for(let j=0;j<=24;j++){let a=j/24*TAU;pos.push(x+w*cos(a),y,z+d*sin(a));uv.push(j/24,i/(pts.length-1))
 if(i*j){let k=i*25+j;ix.push(k-26,k-25,k,k,k-1,k-26)}}}
 let g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(ix);g.computeVertexNormals();return mesh(p,g,c)}
coat(body,brown,0,.531,-.063,.195,.218,.476,12000,.012)
coat(body,brown,0,.544,.18,.205,.245,.239,5100)
coat(body,gold,0,.677,.274,.176,.274,.17,3600,.013).rotation.x=.52
coat(body,cream,0,.537,.345,.133,.219,.079,3000,.013).rotation.x=.24
const paws=[];for(let d of [-1,1]){
 for(let back of [0,1]){
  let x=.123*d,z=back?-.365+.068*d:.242+.042*d
  let leg=group(dog);paws.push({leg,d,back,x,z});taper(leg,back?brown:gold,[[x,.664,z,.014,.02],[x,.56,z,.077,.107],[x,.432,z+.022,.089,.113],[x,.32,z+(back?.043:-.012),.064,.072],[x,.196,z-(back?.064:0),.039,.046],[x,.093,z-.012,.032,.037],[x,.045,z,.04,.047]])
  ball(leg,cream,x,.042,z+.033,.057,.041,.074)
  for(let i of [-1,0,1])ball(leg,cream,x+i*.031,.029,z+.084,.021,.026,.036)
 }
}
let tail=group(body,0,.591,-.407)
curve(tail,brown,[[0,0,0],[0,.12,-.151],[0,.262,-.152],[0,.34,-.066],[0,.351,.033],[0,.273,.119],[0,.198,.1],[0,.18,.06]],.051)
curve(tail,dark,[[0,.265,.12],[0,.196,.10],[0,.176,.061],[0,.207,.032]],.044)
coat(head,gold,0,0,0,.219,.221,.20,9000,.009)
coat(head,cream,0,-.114,.065,.154,.106,.142,2100)
for(let d of [-1,1]){
 let ear=group(head,d*.151,.146,.005);ears.push(ear)
 taper(ear,dark,[[0,.051,0,.016,.019],[d*.032,.034,0,.084,.074],[d*.056,-.012,.021,.082,.079],[d*.065,-.081,.063,.052,.053],[d*.056,-.141,.087,.012,.018],[d*.053,-.147,.087,.001,.001]])
 ball(ear,mask,d*.051,-.08,.11,.027,.045,.011).rotation.z=-d*.26
 coat(head,dark,d*.091,.005,.158,.074,.063,.034,1050,.006).rotation.z=d*.24
 let eye=group(head,d*.092,.007,.184);eyes.push(eye)
 ball(eye,black,0,0,0,.046,.041,.022)
 ball(eye,new T.MeshStandardMaterial({color:0x814526,roughness:.24}),0,0,.012,.032,.034,.016)
 ball(eye,0x160f14,-.002,.003,.024,.022,.025,.009)
 ball(eye,new T.MeshBasicMaterial({color:0xfffbec}),-.012,.016,.031,.007)
 ball(eye,glow,.01,-.011,.033,.0034)
 coat(head,brown,d*.084,.072,.164,.049,.017,.019,420,.007).rotation.z=-d*.29
}
let mouth=group(head,0,-.095,.172)
ball(mouth,black,0,-.017,.045,.111,.057,.106)
let tongue=ball(mouth,0xf77b89,0,-.065,.112,.065,.075,.026);tongue.rotation.x=-.34
coat(head,mask,0,-.036,.209,.109,.082,.12,2400,.005)
for(let d of [-1,1]){
 coat(head,dark,d*.055,-.069,.243,.076,.059,.085,1400,.005)
 for(let i=0;i<3;i++)curve(head,0x624436,[[d*.107,-.06-.013*i,.275],[d*.141,-.061-.016*i,.281],[d*.18,-.066-.02*i,.262]],.0008)}
ball(head,new T.MeshStandardMaterial({color:0x231b1a,roughness:.43}),0,-.034,.323,.08,.051,.05)
for(let d of [-1,1])ball(head,0x0b090d,d*.037,-.035,.365,.016,.01,.008)
function e(a,b,t){let u=Math.max(0,Math.min(1,(t-a)/(b-a)));return u*u*(3-2*u)}
