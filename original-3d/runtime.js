const S=.50/.77
const T=THREE,V=(...a)=>new T.Vector3(...a),C=h=>new T.Color(h),{sin,cos,PI,sqrt,pow,exp}=Math,TAU=2*PI
let seed=71;function rand(){seed=seed*16807%2147483647;return seed/2147483647}
const renderer=new T.WebGLRenderer({alpha:true,antialias:false,preserveDrawingBuffer:true}),scene=new T.Scene(),camera=new T.PerspectiveCamera(50,9/16,.03,120)
renderer.setSize(320,568)
renderer.shadowMap.enabled=false;renderer.shadowMap.type=T.PCFShadowMap
const add=(p,m,x=0,y=0,z=0)=>{m.position.set(x,y,z);p.add(m);return m},group=(p,...a)=>add(p,new T.Group(),...a)
let mats={}
function mat(c){return typeof c=='object'?c:(mats[c]??=new T.MeshLambertMaterial({color:c}))}
function mesh(p,g,c,...a){let m=add(p,new T.Mesh(g,mat(c)),...a);m.castShadow=m.receiveShadow=true;return m}
const cube=new T.BoxGeometry(),sphere=new T.SphereGeometry(1,12,9)
function box(p,c,x,y,z,w,h,l){let m=mesh(p,cube,c,x,y,z);m.scale.set(w,h,l);return m}
function ball(p,c,x,y,z,w,h=w,l=w){let m=mesh(p,sphere,c,x,y,z);m.scale.set(w,h,l);return m}
function rod(p,c,a,b,r,s=r){let u=V(...a),v=V(...b),m=mesh(p,new T.CylinderGeometry(s,r,u.distanceTo(v),9),c,...u.clone().lerp(v,.5).toArray());m.quaternion.setFromUnitVectors(V(0,1,0),v.sub(u).normalize());return m}
function curve(p,c,pts,r){return mesh(p,new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(q=>V(...q))),28,r,7),c)}

const glow=new T.MeshBasicMaterial({color:0xffdf8b})
