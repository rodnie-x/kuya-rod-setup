from engine.core import V,rot,ease
from math import sin,cos,pi
import numpy as np
from functools import lru_cache
from scipy.interpolate import PchipInterpolator
@lru_cache(None)
def path(kind,k):
 r=k=='R';side=-1 if r else 1
 if kind=='morning':
    points=[[-3.37,1.36],[-1.74,1.18],[-.89,.81],[-.38,.54]] if r else [[2.65,-.47],[2.2,.23],[1.55,.34]]
    start=108.17 if r else 107.11;duration=2.24 if r else 1.73;steps=8 if r else 5
 elif kind=='sofa':
    x=-.38 if r else 1.55
    X=2.69 if r else 3.82
    points=[[x,.54 if r else .34],[x+.29,.91],[1.96 if r else 3.1,1.14],[X, .84],[X,-.57]]
    start=110.68 if r else 110.28
    duration=3.32; steps=11
 elif kind=='exiting':
    points=[[.94+side*.566,-3.1],[.94+side*1.08,-2.79],[.94+side*1.09,-1.93],[.94+side*.78,-.34],[.94+side*.595,1.06+.034*side]]
    start=76.32 if r else 76.61
    duration=4.16;steps=12
 else:
    points=[[1.41,-2.03],[1.41,-.78],[1.41,-.32],[.94+side*.566,.3],[.94+side*.566,1.1]]
    start=50.31 if r else 49.38
    duration=3.82 if r else 3.54;steps=10
 p=np.asarray(points);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
 cur=PchipInterpolator(s/s[-1],p);q=np.linspace(0,1,401)
 vel=cur.derivative()(q)
 angles=np.unwrap(np.arctan2(vel[:,0],vel[:,1]))
 return cur,q,angles,start,duration,steps
def gait(kind,k,sec,o,scale,hands,feet,yaw,turn):
 cur,q,angles,start,dur,N=path(kind,k)
 u=(sec-start)/dur
 if u<-.08 or u>1.09:return o,hands,feet,yaw,turn,0,0
 def facing(w):
    a=np.interp(w,q,angles)
    if kind=='sofa':a+= (2*pi-a)*ease(.83,1.045,w)
    return a
 def pos(w):
    x,z=cur(np.clip(w,0,1))
    return V(x,o[1],z)
 w=ease(-.08,.03,u)*(1-ease(1,1.09,u))
 walk=ease(0,.1,u)*(1-ease(.9,1,u))
 ang=facing(u)
 yaw=(yaw+(2*pi if kind=='sofa' and u>.9 else 0))*(1-w)+ang*w
 turn=turn*(1-w)+np.clip(facing(u+.06)-ang,-.29,.29)*w
 A=rot(yaw)
 phase=u*N
 root=pos(u)+A@V(.026*sin(pi*phase)*walk,0,0)
 root=o*(1-w)+root*w
 new=[]
 for j,e in enumerate((-1,1)):
    l=2*np.floor((phase-j)/2)+j
    v=np.clip(phase-l,0,1)
    def plant(i):
        a=(i+.5)/N
        return pos(a)+rot(facing(a))@V(.12*e,0,0)
    p=plant(l-1)*(1-ease(0,1,v))+plant(l+1)*ease(0,1,v)
    p[1]+=.102*sin(pi*v)*walk
    rest=feet[j][0] if feet else o+A@V(.18*e,0,0)
    foot=root+(p-root)/scale
    new.append((foot*w+rest*(1-w),0,A))
    swing=-float(np.dot(p-root,A[:,2]))/scale
    hand=root+A@V(.49*e,.625+.23*abs(swing),.13+.91*swing)
    hands[j]=hands[j]*(1-w)+hand*w
 return root,hands,new,yaw,turn,.043*walk*abs(sin(pi*phase)),walk
