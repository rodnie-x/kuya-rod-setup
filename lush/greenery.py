from cleared import palm,banana,broadleaf,radial,strips
from engine.core import V,up,roll
import numpy as np
from math import sin,cos
def bushes(m,rng,beds):
 blades=[];seed=[]
 for x,z,r,n in beds:
  for j in range(n):
   p=V(x+r*rng.uniform(-1,1),0,z+r*rng.uniform(-.64,.64))
   h=rng.uniform(.16,.59)
   for k in range(8):
    a,b=radial(j+k*2.391)
    mid=p+h*(a*.24+up*.67)
    tip=p+h*(a*rng.uniform(.43,.94)+up*rng.uniform(.45,1.12))
    w=b*h*.119
    blades.append([[p-.03*w,p+.03*w],[mid-w,mid+w],[tip-.01*w,tip+.01*w]]);seed.append(rng.uniform(.06,.98))
   if j%3==0:
    c=p+up*h*1.21
    m.rod(p,c,.011,159,n=5)
    for k in range(6):
     a=k*1.047;m.ball(c+V(.052*cos(a),.052*sin(a),0),(.044,.026,.027),165 if j%2 else 153,R=roll(a),n=6,m=4)
    m.ball(c+V(0,0,.019),.034,163,n=6,m=4)
 strips(m,blades,124,seed)
def grow(m,field=False):
 rng=np.random.default_rng(854)
 for x,z,h in [(-6,-9,8),(-2.3,-8,7.6),(1,-12,9),(5,-8,8.3),(7,-12,10)]:
  palm(m,rng,x,z,h,-.64)
 for x,z,s in [(-6.1,-3.7,1.76),(-3.3,-6,1.34),(2,-7,1.75),(6.7,-3.8,1.8)]:broadleaf(m,rng,x,z,s,False)
 if field:
  for x,z in [(-4,4.6),(5,3.8),(-5,9.7),(6,9.3)]:broadleaf(m,rng,x,z,1.29,False)
  bushes(m,rng,[(s*2.56,z,.87,19) for s in (-1,1) for z in range(-1,12,2)])
  return
 for x,z,h in [(-4.55,-1.9,3.15),(-1.92,-2.28,2.12),(4.41,.29,3.73),(3.24,-2.48,2.66)]:banana(m,rng,x,z,h)
 for x,z,h in [(-5.79,.48,1.24),(4.77,1.29,1.28),(-2.66,-2.1,1.32)]:broadleaf(m,rng,x,z,h,False)
 bushes(m,rng,[(-4.4,-.26,1,43),(-1.62,-.45,.46,26),(4.16,.93,.61,33),(-3.45,2.4,.19,8),(-5.5,2.29,.24,16),(-2.88,4.2,.52,16),(3.54,4.67,.48,20)])
