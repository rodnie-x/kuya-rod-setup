from engine.characters import pose
from engine.characters.presets import CharacterSpec
from engine.core import V,rot,tilt,roll,ease
from engine.scene import Scene
from engine.camera import Shot
import numpy as np,json,bisect
from math import sin,cos,pi
cards=json.load(open('cards')); starts=[c[0] for c in cards]
def index(t):return max(0,min(len(cards)-2,bisect.bisect_right(starts,t)-1))
rod=CharacterSpec('Kuya Rod','swept','#ecac79','#388570','#fff6e5','#151325',ratio=1.055)
from direction import current,seq,cameras,perform,demonstration
lips=np.load('lips.npy')
def world(m):
 def box(x,y,z,w,h,d,k):m.box(V(x,y,z),(w,h,d),k)
 box(0,2.7,-3.5,13,7,.2,80)
 box(0,1.39,1.03,6,.29,1.33,44)
 box(0,1.54,1.03,6,.05,1.33,81)
 box(0,.6,1.05,6,1.45,1.01,82)
 for i in range(-8,9):box(i*.39,.65,1.57,.024,1.34,.039,48)
 for i in range(-5,6):
  box(i*.65,2.1,-3.32,.63,1,.11,82)
  box(i*.65,2.87,-3.32,.63,.49,.11,82)
 for d in [-1,1]:
  x=d*1.91
  box(x,3.37,-3.1,1.62,2.64,.12,34)
  box(x,3.37,-3,.068,2.76,.12,44)
  for y in [2,3.52,4.7]:box(x,y,-3,1.77,.068,.12,44)
  box(d*.7,2.07,-2.82,1.81,.091,.55,44)
  for i in range(5):
   o=V(d*(.22+i*.282),2.15,-2.8)
   m.shape(o,[.105,.117,.1,.085],[0,.047,.24+i*.023,.28+i*.023],(31,32,83,48,35)[i])
   m.ball(o+V(0,.3+i*.023,0),(.103,.037,.103),44)
  o=V(d*1.29,3.96,-1.55)
  m.rod(o,V(o[0],6,o[2]),.018,35)
  m.ball(o,.154,46)
  m.shape(o,[.31,.14,.085],[.02,.23,.25],83)
 box(0,3.59,-3.09,1.96,.62,.17,50)
 for d in [-1,1]:
  o=V(d*1.6,1.58,.65)
  m.shape(o,[.14,.2],[0,.28],32)
  for i in range(7):m.ball(o+V(.13*sin(i*2),.43,.1*cos(i*2)),(.084,.245,.058),83,R=roll(.7*sin(2*i)))
def animate(m,t):
 for side in ([-1,1] if farm else []):
  for i in range(13):
   x=side*(1.25+.52*sin(i*8.3))
   y=1.42+.38*sin(2.9*i)+.08*sin(t+i)
   z=-.93+.25*cos(i*4)
   m.ball(V(x,y,z),(.044,.46,.025),83,R=roll(.86*sin(4*i)+.09*sin(2*t+i)),n=7,m=6)
 i=index(t);a,j,label,title=cards[i];dt=t-a
 if j==6:j=5 if t<274.92 else 3 if t<282.87 else -1 if t<294.052 else 0
 pause=label=='SANDALI';joke=label=='AYON KAY ROD'
 mode=seq[current(t)][1]
 if mode=="D" and t<40:
  demonstration(m,t);return
 if mode=="D":mode="P"
 talk,width,teeth,tongue=lips[min(17999,round(t*60))]
 m.uniforms.update(glint=float(talk),burst=(float(width),float(teeth),float(tongue)))
 # Adapt movement to each beat while keeping real-time speech and blinking.
 phase=t if demo else 15*(t-a)/(cards[i+1][0]-a)
 x,b,hands,face,yaw,nod,bank=perform(m,phase,i,mode,pause,joke)
 from acting import acting
 x,b,yaw,nod,bank,lean=acting(m,phase)
 face="blink" if any(abs((t if demo else t%15)-z)<.056 for z in (1.19,2.84,5.27,6.58,10.68,13.28)) else "smile"
 first=len(m.v)
 h,H=pose(m,t,rod,V(x,0,0),lean=lean,turn=yaw,nod=nod,bank=bank,bob=b,hands=hands,expression=face)
 m.head_target=h
 for d in [-1,1]:
  m.ball(h+H@V(.46*d,-.077,-.03),(.083,.125,.076),84)
 for l in range(-5,6):
  m.ball(m.chest(.047*l,.92+.0046*l*l,.338-.004*l*l),.031,31,n=9,m=6)
 # Shallow character relief facing the camera, retaining depth on the set.
 axis=m.eye-h
 axis=axis/np.linalg.norm(axis)
 for vertices in m.v[first:]:
  xyz=vertices[:,:3]
  xyz-=.73*((xyz-h)@axis)[:,None]*axis
 o=V(.255,1.569,.925)
 if os.path.exists("plan.json"):
  from objects import prop
  prop(m,o,t,a,cards[i+1][0],title);return
 def pt(x,y,z):return o+V(x,y,z)
 def ball(x,y,z,r,k,**kw):m.ball(pt(x,y,z),r,k,**kw)
 def cyl(y,r,h,k):m.shape(pt(0,y,0),[.001,r,r,.001],[0,.001,h,h+.001],k,n=28)
 def steam(y):
  for u in range(3):
   f=(t*.65+u*.33)%1
   m.air.emit(pt(.087*sin(7*f+u),y+.44*f,.01),.14+.14*f,.91*(1-f),2,u)
 if j==-1 or (j==0 and 14.286<=t<22.78):return
 if j==0:
  m.shape(o,[.01,.29,.369,.378,.36,.001],[0,.003,.1,.49,.56,.56],31)
  cyl(.5,.386,.065,35)
  m.box(pt(0,.243,.375),(.29,.214,.055),35)
  ball(0,.278,.415,(.046,.024,.01),46 if t>44 else 72)
  m.box(pt(0,.161+(.047 if t>44 else 0),.425),(.146,.055,.065),32)
  for d in [-1,1]:ball(.38*d,.45,0,(.105,.048,.084),35)
  lift=2.35*(ease(24,24.39,t)-ease(27.85,28.25,t))+1.79*ease(296.38,297.43,t)+(ease(3.3,4,t)-ease(10.25,10.7,t))+.45*ease(296,297,t)
  ball((.65 if t<12 else .24)*lift,.577+.46*lift,.06*lift,(.39,.085,.39),83,R=roll(-.68*lift))
  ball((.74 if t<12 else .33)*lift,.67+.46*lift,.06*lift,(.112,.059,.09),35)
  if t<295:steam(.65)
  if t>=295:
   cyl(.566,.335,.011,35)
  if 24.39<t<27.85:
   cyl(.566,.337,.011,85)
   for u in range(17):
    ball(.26*sin(2.4*u)*u/17,.589,.26*cos(2.4*u)*u/17,(.052,.022,.027),31,R=rot(u))

  if 3.3<t<11.8:
   y=.43+.32*lift+.056*sin(t*11)
   ball(.1,y,.15,(.107,.167,.092),31)
   for d in [-1,1]:
    ball(.1+.042*d,y+.03,.24,.015,35)
    m.rod(pt(.1+d*.09,y,.15),pt(.1+d*.18,y+.089*sin(11*t),.15),.011,35)
   ball(.1,y-.025,.243,(.031,.014,.006),32)
 elif j==1:
  m.shape(o,[.01,.31,.375,.354,.26,.24],[0,.015,.136,.29,.444,.45],32)
  cyl(.445,.247,.032,35);cyl(.477,.217,.007,85)
  for d in [-1,1]:
   m.rod(pt(.32*d,.24,0),pt(.405*d,.53,-.06),.031,35)
  for n in range(16):
   def arc(a):return pt(.405*cos(a),.53+.321*sin(a),-.06)
   m.rod(arc(n*pi/16),arc((n+1)*pi/16),.042,35)
  m.rod(pt(-.27,.16,.12),pt(-.49,.32,.14),.092,32)
  m.rod(pt(-.49,.32,.14),pt(-.61,.56,.15),.063,32)
  m.rod(pt(-.60,.54,.15),pt(-.625,.59,.15),.078,35)

  for k in range(13):
   f=(t*(1.16+.042*k)+.41*k)%1
   ball(.16*cos(2*k),.48+.13*f,.16*sin(2*k),(.025 if 75.35<t<79.16 else .055)*(1-f**3),86,n=9,m=6)
  steam(.49)
 elif 112<=t<132.47:
  from items import coffee
  coffee(m,t)
 elif j==2:
  cyl(0,.35,.04,31);cyl(.04,.216,.405,83);cyl(.445,.19,.005,87)
  for k in range(13):
   q=pi*k/12
   ball(.198+.131*sin(q),.24+.123*cos(q),0,.036,83)
  if t<130:steam(.46)
  if 124.26<=t<130.03:
   m.box(pt(-.38,.52,.15),(.18,.36,.045),35,R=roll(-.17))
   ball(-.39,.64,.184,.032,86)
   m.uniforms['flash']=max(0,cos(17.4*t))**14*2

  if t>=130:
   for n in range(3):m.box(pt(.085*cos(n*2.1),.464,.085*sin(n*2.1)),(.101,.08,.09),88,R=rot(t*.11+n))
 elif j==3:
  for d in ([-1,1] if 159.59<t<178 else [0]):
   o=V(.164+.305*d,1.569,.925)
   if t<159.59 or t>=178:
    cyl(0,.192,.51,85)
    cyl(.505,.198,.052,86)
    cyl(.553,.207,.024,31)
    cyl(.576,.18,.006,86)
   else:
    m.shape(o,[.145,.165,.166,.087,.082],[0,.05,.52,.65,.7],85 if d<1 else 86)
    cyl(.694,.097,.095,32 if d<1 else 83)
   if 139.2<=t<142:
    pivot=pt(-.18,.38,.255)
    for idx in range(12):
     m.ball(pivot+V(.064*cos(idx*pi/6),.064*sin(idx*pi/6),0),.019,48)
    m.rod(pivot+V(.058,0,0),pivot+V(.27,0,0),.021,48)
    for edge in [.18,.25]:m.rod(pivot+V(edge,0,0),pivot+V(edge,-.055,0),.02,48)
   if d<1 and not (159.59<t<170):
    for k in range(18):
     z=k*7.7
     ball((.165 if 159.59<t<178 else .195)*sin(z),.05+.435*((k*.382-.065*t)%1),(.165 if 159.59<t<178 else .195)*cos(z),(.017,.029,.018),31,n=8,m=5)
 elif j==4:
  if 191.59<=t<195.78:
   u=ease(191.8,195.3,t)
   for i in range(9):
    a=i*2.4; r0=.118*(1-u); k=ease(191.65+i*.18,193.4+i*.2,t)
    m.box(pt(r0*sin(a)+((i%3)-1)*.086*u,.406+.045*k+.05*(1-u)*sin(t*5+i),r0*cos(a)+(i//3-1)*.086*u),(.073,.09,.073),88 if k>.5 else 86,R=rot(a*(1-u)))
  cyl(0,.236,.033,86)
  cyl(.033,.227,.337,85)
  for i in range(42):
   a=i*pi/21
   def rim(u):return pt(.246*sin(u),.53,.246*cos(u))
   m.rod(rim(a),rim(a+pi/21),.012,86)
  for d in [-1,1]:m.rod(pt(.231*d,.02,0),pt(.246*d,.53,0),.013,86)
  cyl(.37,.244,.021,85)
  size=.014 if joke else .256*(1-ease(213.1,222.2,t))
  if 191.59<=t<195.78:size=0
  if 198.59<=t<204.73:size=.185+.086*ease(198.7,202.1,t)
  if size>.001:m.box(pt(0,.39+size*(.105+.023*sin(4*t)),0),(size,size,size),88,R=rot(t*.63)@tilt(.22))
  if t>=226.4:
   for k in range(9):
    ball(.13*cos(k*2.4),.553+.14*(k/9),.13*sin(2.4*k),.08,[31,48,32,83][k%4])
   ball(0,.69,0,.162,96)
   m.rod(pt(.107,.53,0),pt(.29,.922,0),.017,31)
  if 209<=t<224.77:m.shape(o,[.253,.254],[.379,.391],32)
 else:
  m.rod(pt(-1.5,.72,-.23),pt(1.5,.72,-.23),.011,35)
  gust=ease(252,255,t)-ease(260,263,t)
  R=roll((.063+.24*gust)*sin(3.6*t+.64*sin(t*2.1)))
  if 254.27<t<261.55:
   for n in range(8):
    f=(t*.94+n*.137)%1
    m.ball(pt(-.63+1.18*f,.22+.51*((n*.37)%1),.11),(.076,.007,.008),86)

  origin=pt(0,.69,-.218)
  def cloth(x,y,z,dim,k):m.box(origin+R@V(x,y,z),dim,k,R=R)
  cloth(0,-.29,0,(.46,.58,.08),83)
  for d in [-1,1]:
   cloth(d*.273,-.097,0,(.125,.192,.08),83)
   cloth(d*.158,0,.064,(.039,.113,.048),48)
   cloth(d*.186,-.301,.043,(.023,.512,.01),31)
  cloth(0,-.049,.048,(.152,.055,.01),31)
  for k in range(6):
   f=(t*.83+k*.18)%1
   ball(.14+.3*f,.23+.47*f+.084*sin(k*8),.1,.026*(1-f),85,n=8,m=5)
 if joke and j in (2,4):
  # A ghostly coffee bill or a sporting ice cube.
  y=.67+.081*sin(5*t)
  if j==2:
   ball(0,y,0,(.146,.167,.127),31)
   for d in [-1,1]:ball(.159*d,y+.05*sin(t*9),0,.044,31)
  else:
   m.box(pt(0,y,0),(.258,.251,.235),86)
   for d in [-1,1]:
    ball(.109*d,y-.135+.041*sin(10*t+d),.077,(.072,.053,.109),31)
  for d in [-1,1]:ball(.055*d,y+.014,.119,.017,35)
  ball(0,y-.045,.127,(.024,.027,.012),35)
shader="""void deform(inout vec3 p,inout vec3 n){}
void paint(inout vec3 col,int k,vec3 p,vec3 n,float nl,float a,float grit){
float L=.61+.39*nl+.13*n.z;
if(k==97)col=vec3(.16,.61,.94);
if(k==98)col=vec3(.91,.93,.98);
if(k==96)col=vec3(.568,.179,.776)*L;
if(k==93)col=vec3(.031,.082,.18);
if(k==94)col=vec3(.055,.179,.26);
if(k==95)col=vec3(.027,.404,.618);
if(k==80)col=vec3(.15,.32,.38);
if(k==81)col=vec3(.70,.455,.25)*L+.042*sin((p.z+p.y*.62)*155.+sin(p.x*5.)+sin(30.*p.z+p.x))+.022*sin((p.z+p.y*.62)*490.+sin(p.x*11.));
if(k==82)col=vec3(.055,.235,.26);
if(k==83)col=vec3(.32+.12*sin(p.x*12.),.62,.12)*L;
if(k==84)col=vec3(.82,.39,.22)*L;
if(k==85)col=vec3(.056,.622,.97)*L;
if(k==86)col=mix(vec3(.14,.66,.86),vec3(.89,1.,1.),clamp(.48+n.y*.26+.23*sin(15.*p.y+p.x*4.)+.15*sin(18.*p.z+6.*p.x),0.,1.))*L;
if(k==87)col=vec3(.154,.048,.022);
if(k==88)col=vec3(.96,1.,1.1)*L;
}"""
import os
from sets import outside,cafe,lab,ice
env=os.getenv('SET','kitchen')
shots=cameras()
from camera_path import build
from tracking import follow, episode_camera
demo=os.path.exists("ice-demo")
farm=demo or env=="farm"
path=follow(animate) if demo else episode_camera()
for shot in shots:shot.spline=path
if env in ('lab','ice'):
 world=lab if env=='lab' else ice
 for shot in shots:shot.light='alpine' if env=='lab' else 'noon'
if env=='yard':
 world=outside
 for shot in shots:shot.light='noon'
if env=='cafe':
 world=cafe
 for shot in shots:shot.light='dusk' 
def farm_world(m):
 for n in range(8):m.box(V(0,1.35-.16*n,1.48),(6,.155,.11),81)
 for j in range(6):
  m.box(V(0,1.495,.48+.223*j),(6,.14,.22),81)
 for x in (-1.6,1.6):
  m.rod(V(x,.1,-1.4),V(x,1.91,-1.4),.067,81)
 for y in (1.22,1.73):
  m.rod(V(-5,y,-1.45),V(5,y,-1.45),.042,81)
if farm:
 world=farm_world
 for shot in shots:shot.light='noon'
scene=Scene(300,shots,world,animate,(rod,),music=0,signs=('ROD','KUYA ROD','ROD'),shader=shader)
