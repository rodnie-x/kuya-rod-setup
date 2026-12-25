from engine.core import V,rot,tilt,roll,ease
from engine.camera import Shot
from math import sin,cos,pi
import numpy as np,bisect
from scipy.interpolate import PchipInterpolator
# Shot list. Each cut follows the narration. H host, T table, X insert,
# F tight face, D molecule demonstration, B bird's eye, S side, P prop.
edit='''0 H
2.54 T
4.28 P
7.1 X
9.28 H
10.74 F
11.94 H
14.28 F
16.76 S
21.52 H
24.39 B
27.85 T
31.22 H
33.01 D
37.06 P
41.32 H
44.1 X
46.49 S
50.83 F
54.18 H
56.85 T
61.56 B
63.49 S
66.0 F
68.51 H
69.71 P
73.28 H
75.35 X
79.16 D
84.31 T
87.89 H
91.53 P
94.26 F
97.81 T
100.62 B
102.05 P
105.43 H
107.76 F
108.96 X
112 H
114.48 D
118.28 S
121.69 P
124.26 T
127.45 P
130.03 F
133.36 H
135.46 S
139.2 X
142 H
144.66 F
145.86 T
147.85 D
152.22 P
156.41 H
158.48 T
162.22 B
166.3 H
169.66 P
173.5 S
177.71 F
180.4 T
182.56 H
185 B
186.13 P
189.18 T
190.4 F
191.6 D
195.77 H
198.59 D
204.72 T
209.04 X
213.1 H
215.49 P
219.88 S
224.77 T
227.3 P
230.45 T
233.92 P
236.12 H
239.97 S
242.65 F
243.85 T
247.25 D
250.78 H
254.27 P
257.68 S
261.55 H
265.4 T
268.34 F
271.11 H
274.42 P
277.09 D
281.35 T
285.65 F
289.51 H
294.05 X
295.79 H
297.31 B
299.05 F'''
seq=[(float(a),b) for a,b in (x.split() for x in edit.splitlines())]
import os,json
if os.path.exists("plan.json"):seq=[tuple(x) for x in json.load(open("plan.json"))["shots"]]
cuts=[a for a,b in seq]+[300.]
def current(t):return max(0,min(len(seq)-1,bisect.bisect_right(cuts,t)-1))
def cameras():
 shots=[]
 for k,(a,mode) in enumerate(seq):
  x,y,z,dist,up={'H':(-.159,2.648,.06,3.66,.27),'T':(.035,2.24,.4,4.94,.45),'F':(-.17,2.846,0,3.08,.04),'P':(.24,1.985,.92,2.84,1.31),'X':(.26,1.969,.99,2.34,.69),'B':(.244,1.67,.935,1.48,2.37),'S':(-.014,2.43,.22,4.59,.69),'D':(15,2.51,0,4.36,.24)}[mode]
  if a in (162.22,169.66):dist+=.64
  if a==209.04:up=0.11
  if a==139.2:y+=.08
  if a==4.28:y+=.13
  if a==297.31:dist=.84;up=2.77
  keys=[]
  for q in (0,.35,.71,1):
   u=(q-.5)*2
   pan=.062*sin(4*k)+.082*cos(k*1.64)*u
   if mode=='S':pan=.223*(-1 if k%3==0 else 1)+.068*u
   if mode in 'PBX':pan=u*(.17+.12*sin(k))+.1*cos(2*k)
   if mode=='F':pan=.058*u
   if mode=='D':pan=.16*u
   f=dist*(1+(.05*cos(1.7*k)-.02)*u)
   keys.append((a+q*(cuts[k+1]-a),(x+f*sin(pan),y+up+.07*cos(k)*u,z+f*cos(pan)),(x,y+.024*u,z),40.,1.4*sin(k)*u))
  shots.append(Shot('cut'+str(k),a,keys,light='noon' if mode=='D' else 'dawn',shadow=((0,2,0),6),sd=.17))
 return shots
def demonstration(m,t):
 center=V(15,2.55,0)
 m.box(center+V(0,0,-1.65),(9,9,.16),93)
 for i in range(-7,8):
  for d in [-1,1]:
   m.box(center+V(i*.34 if d<0 else 0,0 if d<0 else i*.34,-1.54),(.007,6,.01) if d<0 else (6,.007,.01),94)
 k=current(t);dt=t-cuts[k];u=dt/(cuts[k+1]-cuts[k])
 ice=190<t<205;fog=114<t<149 or t>275
 if not ice:
  m.box(center+V(0,-1.05,.12),(3,.54,1.19),95)
  for i in range(12):
   alpha=i*2.399
   r=(.12+.47*((i*7)%11)/11)
   f=((dt*(.19+.012*i)+i*.178)%1)
   if fog:f=1-f
   p=center+V(r*sin(alpha+.46*dt),-.81+1.82*f,.4*cos(alpha))
   if t<90 and t>70:
    m.ball(p,.034+.074*f,86,n=14,m=9)
   else:
    m.ball(p,.079,32)
    for d in [-1,1]:m.ball(p+rot(i+dt)@V(.082*d,.06,0),.049,31,n=10,m=7)
 else:
  g=ease(.07,.88,u) if t<198 else 1-ease(.15,.85,u)
  for i in range(12):
   a=pi*i/3+.23*dt
   p=center+V((.31+.26*g)*cos(a),(.28+.129*g)*(1 if i<6 else -1),(.31+.26*g)*sin(a))
   p+=V(sin(4*dt+i),.9*cos(i*3+dt*4),.3*sin(i))*.14*(1-g)
   m.ball(p,.112,85)
   for d in [-1,1]:m.ball(p+rot(a)@V(.111*d,.084,0),.063,31)
   if g>.36:m.rod(p,p+V(0,-2*g*.406 if i<6 else 2*g*.406,0),.012,86)
# Motion phrases follow word accents, with nonperiodic holds between gestures.
import json
phon=json.load(open('phones.json'))
rng=np.random.default_rng(417)
nodes=[0.]
poses=[[.1,.1,.1,0,0]]
blink=[]
t=0
while t<300:
 t+=rng.uniform(1.85,4.9);blink.append(t)
for w,c,a,b,_ in phon:
 if c not in 'aeiou' or a<nodes[-1]+.53:continue
 g=rng.integers(6)
 r=rng.uniform(.05,.32,2)
 if g in (1,2,3,5):r[g%2]=rng.uniform(.56,.96)
 if g==4:r[:]=rng.uniform(.48,.83)
 if w in ('rod','ako','ikaw','mama','paano','bakit'):r[0]=.96
 nodes.append(a)
 poses.append([*r,rng.choice([.02,.09,.23,.88]),rng.uniform(-.066,.066),rng.uniform(-.05,.05)])
nodes.append(301.);poses.append([.1,.15,.1,0,0])
body=PchipInterpolator(nodes,poses)
blink=np.array(blink)
def perform(m,t,i,mode,pause,joke):
 L,R,gaze,bank,sway=body(t)
 k=current(t);a=cuts[k];u=(t-a)/(cuts[k+1]-a)
 if mode in 'FH':gaze*=.21
 if mode in 'BPX':gaze=.82
 if mode=='S':gaze=.36+.33*u
 if t<12:gaze=body(t)[2]*(.21+.79*ease(2.12,2.89,t))*(1-ease(3.49,4.14,t))+.82*ease(3.49,4.14,t)*(1-ease(8.74,9.39,t))+.21*body(t)[2]*ease(8.74,9.39,t)
 if pause:
  gaze=0;bank=.071*sin(i*1.36);L=.22;R=.126
 if 14.29<t<16.77:L=.92-.2*u
 if 285.65<t<293.07:R=.7+.15*sin(3*t)
 if t>295.79:gaze=ease(295.85,296.48,t)-ease(298.68,299.11,t)
 if 242.6<t<243.8:bank=-.11
 x=-.174+sway*.77
 b=bank*.28+.007*sin(2.83*t)
 # Keep wrists planted on the counter between speech cues.
 present=ease(6.54,7.58,t)-ease(9.95,10.88,t)
 shrug=ease(13.28,13.94,t)-ease(14.24,14.85,t)
 hands=[]
 for d in (-1,1):
  rest=V(-.174+d*.455,1.65,.505)
  offer=V(.46,2.205,.605)
  wrist=rest+(offer-rest)*present*(d==1)
  wrist+=(V(x+d*.445,2.14+b,.375)-rest)*shrug
  hands.append(wrist)
 face='blink' if np.min(abs(blink-t))<.057 else 'surprised' if (pause and i%3!=0) or t>299 or (u<.21 and i%4==1) else 'determined' if joke or (pause and i%3==0) else 'smile'
 return x,b,hands,face,.385*gaze-.048+bank,.37*gaze+.59*sway-.022,bank
