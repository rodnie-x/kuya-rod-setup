import numpy as np
from scipy.interpolate import CubicSpline
from moves import takes
import os,json
fresh=os.path.exists("plan.json")
if fresh:takes={}
from direction import seq,cuts,current
from math import sin,cos
def orbit(v):
 ang,r,h,x,y,z,lens,bank=v
 ang=np.deg2rad(ang)
 d=np.array([r*np.sin(ang),h,r*np.cos(ang)])
 l=np.linalg.norm(d)
 return np.r_[d+[x,y,z],-d/l,l,lens,bank]
def pose_at(i,t):
 a,mode=seq[i]
 u=2*(t-a)/(cuts[i+1]-a)-1
 angle=sin(i*4)*7+u*cos(i*1.63)*5
 v=dict(H=[angle,3.74,.27,-.158,2.63,.06,40,0],S=[(-1 if i%3==0 else 1)*17+6*u,4.63,.48,-.015,2.4,.23,42,1],T=[angle,4.82,.49,.04,2.24,.39,41,0],F=[u*3,3.1,.065,-.17,2.825,0,40,0],B=[11*u+7,1.88,2.39,.22,1.87,.96,41,-1],P=[angle*1.6,2.95,1.12,.24,1.97,.92,40,0],X=[10*u,2.5,.71,.24,1.995,.97,40,-1],D=[9*u,4.36,.24,15,2.51,0,40,0])[mode]
 if a in (162.22,169.66):v[1]+=.62;v[3]=.16
 if a==297.31:v=[u*10,.84,2.77,.244,1.67,.935,40,0]
 if a==209.04:v[2]=.11
 if a==139.2:v[4]+=.09
 if mode in 'XP' and 230<t<275:v[2:6]=[.22,.25,1.97,.72]
 if mode in 'XP' and 56<t<97:v[3]=.12;v[1]+=.34
 if mode in 'XP' and 224<t<230:v[4]=2.1
 v[1]*=1+(.04*cos(i*1.7)-.024)*u
 return np.array(v)
def build():
 keys={}
 for i,(a,mode) in enumerate(seq):
  b=cuts[i+1]
  for u in [.26,.69]:
   t=a+(b-a)*u
   keys[t]=pose_at(i,t)
  if i and mode!='D' and seq[i-1][1]!='D':
   quick=mode=='F' or a in [44.1,63.49,139.2,186.13,227.3,268.34,297.31]
   half=min(.31 if quick else .72,(b-a)*.29,(a-cuts[i-1])*.29)
   for t in list(keys):
    if abs(t-a)<half+.16:del keys[t]
   l,r=pose_at(i-1,a-half),pose_at(i,a+half)
   keys[a-half]=l;keys[a+half]=r
   mid=(l+r)/2;mid[0]+=(-1)**i*(5 if quick else 3);mid[2]+=.10;mid[-1]=(-1)**i*(3.2 if quick else .9)
   keys[a]=mid
   for t,p in [(a-half-.09,l),(a+half+.09,r)]:
    if min(abs(t-k) for k in keys)>.06:keys[t]=p
 for a,b,data in takes.values():
  if b==63.49:
   for t in list(keys):
    if b<t<64.54:del keys[t]
   keys[64.42]=pose_at(current(64.42),64.42)
  a,b=np.ceil([a*60,b*60])/60
  for t in list(keys):
   if a-.3<t<b+.3:del keys[t]
  for row in data:keys[a+row[0]*(b-a)/data[-1][0]]=np.array(row[1:])
  if a>0:keys[a-.12]=keys[a]
  keys[b+.12]=np.array(data[-1][1:])
 # Separate camera paths at changes of location and at diagram inserts.
 borders=[0,56.8525,97.808,135.4623,182.5595,230.4538,274.92,282.87,300]
 if fresh:borders=[a for a,_ in json.load(open("plan.json"))["locations"]]
 for i,(a,m) in enumerate(seq):
  if m=='D':borders.extend([a,cuts[i+1]])
 borders=sorted(borders)
 paths=[]
 for a,b in zip(borders,borders[1:]):
  subset={t:p for t,p in keys.items() if a<=t<b and ('D'==seq[current((a+b)/2)][1])==(p[3]>10)}
  for t in [a,b]:
   if not subset or min(abs(t-k) for k in subset)>.12:
    q=t+.001 if t==a else t-.001
    subset[t]=pose_at(current(q),q)
  x=sorted(subset)
  paths.append(CubicSpline(x,[subset[t] for t in x],bc_type='clamped'))
 def camera(t):
  i=np.searchsorted(borders,t,side='right')-1
  p=paths[i]
  return orbit(p(np.clip(t,p.x[0],p.x[-1])))
 return camera
