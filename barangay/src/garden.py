from engine.core import V, tilt, roll, Mesh
from math import sin, cos, pi
import numpy as np

# Static meshes are built once. Each flower has a fluted corolla and a raised seed disc.
def build():
    m=Mesh()
    rng=np.random.default_rng(17)
    random=rng.uniform
    for i in range(35):
        x=-2.5+.21*i
        m.box(V(x,.445,-4.21),(.14,.9,.064),98)
        m.shape(V(x,.893,-4.21),[.096,.003],[0,.14],98,0,n=5)
    for y in (.29,.68):m.box(V(1,y,-4.24),(7.6,.085,.10),98)
    for row in range(3):
        for i in range(25):
            x=-2.2+.263*i+random(-.08,.08)
            z=-1.47+.42*row+random(-.09,.09)
            if abs(x-.94)<.48 or abs(x-.14)<.54:continue
            h=random(.39,.69)-.085*row
            m.rod(V(x,0,z),V(x,h,z),.013,99)
            for j in range(5):
                a=j*2.4+i
                point=V(.17*cos(a),.14+.06*sin(a),.17*sin(a))
                p=V(x,h*(.08+.107*j),z)
                side=V(-.052*sin(a),0,.052*cos(a))
                blade=np.array([[p,p,p],[p+.54*point-side,p+.54*point+V(0,.046,0),p+.54*point+side],[p+point,p+point,p+point]])
                m.add(blade,99 if j%2 else 83,0)
            R=roll(random(-.51,.51))@tilt(random(.62,1.45))
            a=np.linspace(0,2*pi,41)
            w=random(.086,.148)
            r=w*(.91+.09*np.cos(10*a))
            ring=np.stack((np.cos(a)*r, .017*np.cos(10*a), np.sin(a)*r),1)
            p=V(x,h,z)
            bloom=np.stack([ring*.02,ring*.48+V(0,.022,0),ring+V(0,.037,0)])
            m.add(bloom@R.T+p,100 if i%3 else 101,0)
            m.ball(p+R@V(0,.026,0),(.045,.022,.045),102,R=R,n=10,m=6)
    for i in range(185):
        x=random(-2.3,4.3)
        z=random(2.97,4.62) if i%2 else random(-.22,.37)
        for j in range(5):
            a=i+j*2.4
            p=V(x,.003,z)
            point=V(.142*cos(a),random(.08,.31),.116*sin(a))
            side=V(-.022*sin(a),0,.022*cos(a))
            m.add(np.array([[p-side,p+side],[p+point*.42+V(0,.046,0)-side,p+point*.42+V(0,.046,0)+side],[p+point,p+point]]),95 if j%2 else 99,0)
    return m.pack()
v,f=build()
def garden(m):
    m.v.append(v)
    m.i.append(f+m.count)
    m.count+=len(v)
