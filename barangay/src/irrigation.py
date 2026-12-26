"""San Isidro mill run. x along the channel, z toward the camera."""
from engine.core import V,rot,roll,tilt
import numpy as np
from math import sin,cos,pi
def bank(m):
 def b(x,y,z,w,h,d,k):m.box(V(x,y,z),(w,h,d),k)
 b(0,-.084,-.9,56,.156,14,83)
 b(0,-.084,16.7,56,.156,18,83)
 b(0,-.275,6.9,56,.11,1.65,133)
 rng=np.random.default_rng(108)
 for z in (6.05,7.76):
    b(0,-.18,z,56,.34,.21,113)
    for j in range(43):
        x=-9+.46*j
        b(x,-.065,z,.453,.21+rng.uniform(-.03,.04),.27,111)
        if j%3==0:
            for a in range(5):
                p=V(x+rng.uniform(-.2,.2),0,z+(.22 if z>7 else -.22))
                m.rod(p,p+V(rng.uniform(-.12,.12),rng.uniform(.12,.29),rng.uniform(-.09,.09)),.015,99)
 for x in (-.48, .57):
    for z in (5.93,7.87):
        b(x,.15,z,.105,.7,.105,113)
        b(x,.49,z,.127,.062,.127,112)
    b(x,.39,6.9,.074,.067,2.09,81)
 for i in range(11):b(.045,.077,5.91+.198*i,1.1,.085,.189,81 if i%3 else 112)
 for z in (6.32,7.48):
    for x in (-1.71,-1.01):
        m.rod(V(x,-.28,z),V(-1.36,.36,z),.052,113)
    b(-1.36,.31,z,.22,.16,.154,81)
 m.rod(V(-1.36,.36,6.22),V(-1.36,.36,7.57),.059,82)
def current(m,t):
 C=V(-1.36,.36,6.9)
 for i in range(12):
    a=i*pi/6-.84*t
    R=roll(a)
    def p(x,z):return C+R@V(x,0,z)
    for z in [-.36,.36]:
        m.rod(p(.0,z),p(.55,z),.025,112)
        m.rod(p(.51,z),C+roll(a+pi/6)@V(.51,0,z),.036,113)
    m.box(p(.535,0),(.194,.046,.86),81 if i%2 else 112,R=R)
 for z in (-.39,.39):
    m.ball(C+V(0,0,z),(.127,.127,.08),113,n=10,m=6)
 for j in range(46):
    x=(j*2.711-t*.77)%13-5
    z=6.29+1.18*(.5+.5*sin(j*7.77))
    m.box(V(x,-.214,z),(.13+.09*sin(6*j+t),.009,.016),134)
