"""Fixed barangay planting plan. Positions are in metres in the yard's world space."""
import numpy as np
from math import sin, cos, pi
from engine.core import V, up, unit, roll, tilt, triangles
from mango import limb

def strips(m,points,kind,seeds):
    # Batched strips with a central fold. Store a local coordinate for wind and veins.
    a=np.array(points,dtype='f4')
    n,h,w,_=a.shape
    q=np.zeros((n,h,w,11),'f4')
    q[:,:,:,:3]=a
    face=unit(np.cross(np.gradient(a,axis=1),np.gradient(a,axis=2)))
    q[:,:,:,3:6]=np.where(face[:,:,:,1:2]<0,-face,face)
    q[:,:,:,6]=np.linspace(-1,1,w)
    q[:,:,:,7]=np.linspace(0,1,h)[None,:,None]
    q[:,:,:,9]=kind
    q[:,:,:,10]=np.asarray(seeds)[:,None,None]
    m.v.append(q.reshape(-1,11))
    m.i.append((triangles(h,w)[None,:]+(h*w)*np.arange(n,dtype='i4')[:,None]+m.count).ravel())
    m.count+=n*h*w

def radial(a):
    return V(cos(a),0,sin(a)),V(-sin(a),0,cos(a))

def palm(m,rng,x,z,height,lean):
    u=rng.uniform
    base=V(x,-.09,z)
    path=[base+V(lean*(1-(1-t)**1.7),height*t,.43*sin(t*3.2)) for t in np.linspace(0,1,11)]
    limb(m,path,[.221,.156,.141,.133,.128,.12,.116,.116,.105,.115,.145],117,11)
    top=path[-1]
    size=min(1.2,height/6.6)
    for i in range(6):
        d,_=radial(i*2.4)
        m.ball(top+d*.151-up*u(.08,.25),(.116,.15,.116),118,u(),n=7,m=5)
    leaflets=[];seeds=[]
    near=z>-14
    for i in range(14 if near else 11):
        d,b=radial(2.4*i+u(-.22,.22))
        span=u(1.73,2.5)*size
        tip=(1.45-i*.23+u(-.19,.19))*size
        arc=size*u(.47,.99)
        def spine(t):return top+d*span*t+up*(tip*t+4*t*(1-t)*arc)+b*.22*t*t
        limb(m,[spine(t) for t in np.linspace(0,1,9)],np.linspace(.039,.005,9),119,5)
        N=12 if near else 7
        tint=u(.04,.95)
        for t in np.linspace(.09,.99,N):
            a=spine(t)
            for j in [-1,1]:
                length=(.13+.58*sin(t*pi)**.64)*size*u(.83,1.12)
                v=(b*j*.63+d*(.26+t*.64)-up*(.47+.33*t))*length
                mid=a+v*.49+up*.092*size
                w=d*span/N*.43
                leaflets.append([[a-w*.61,a+w*.61],[mid-w,mid+w],[a+v-w*.02,a+v+w*.02]])
                seeds.append(tint+u(-.14,.14))
    strips(m,leaflets,119,seeds)

def banana(m,rng,x,z,height):
    u=rng.uniform
    base=V(x,-.04,z)
    end=base+V(u(-.17,.17),height*.57,.1)
    limb(m,[base,.5*(base+end),end],[.127,.093,.061],120,10)
    for j in range(11):
        d,b=radial(2.4*j+u(-.25,.25))
        h=height*(.57-j*.074)
        length=u(.32,.56)*height*(.52+.55*sin(j*.224))
        def mid(t):return end+d*t*length+up*(t*h+t*(1-t)*height*.95)
        limb(m,[mid(t) for t in np.linspace(0,1,9)],np.linspace(.023,.003,9),120,5)
        blade=[];seeds=[]
        hue=u(0,1)
        for sign in [-1,1]:
            for t in np.linspace(.16,.95,18):
                seg=[]
                width=height*.086*(sin(pi*t)**.55)*u(.88,1.08)
                for f in [0,.56,1.]:
                    def side(s):
                        return mid(s)+b*sign*f*width+up*width*f*(.21-f*.59)+d*(.123*f)
                    seg.append([side(t),side(t+(.046 if f<.2 else u(.033,.049)))])
                blade.append(seg);seeds.append(hue+u(-.054,.054))
        strips(m,blade,121,seeds)

def broadleaf(m,rng,x,z,s,fruit):
    u=rng.uniform
    base=V(x,-.045,z)
    fork=base+V(u(-.18,.18),1.71,.09)*s
    limb(m,[base,base+V(.079,.49,.017)*s,fork,fork+up*1.1*s],[.243*s,.17*s,.127*s,.062*s],122,10)
    leaves=[];seeds=[]
    shade=u(.02,.54)
    near=z>-11
    for j in range(13 if near else 9):
        d,b=radial(2.4*j+u(-.21,.22))
        center=fork+s*(d*(1.42-j*.101)+up*(.94+.107*j+u(-.2,.23)))
        joint=fork+.46*(center-fork)+b*.23*s
        limb(m,[fork,joint,center],[.094*s,.064*s,.019*s],122,7)
        radius=s*u(.693,.96)
        m.ball(center,(radius,.795*radius,.92*radius),123,shade+u(-.12,.3),n=10,m=7)
        # Individual sprigs break up the outline of the shaded interior.
        for k in range(37 if near else 12):
            a,w=radial(k*2.4)
            elev=u(-.72,.96)
            p=center+radius*(a*np.sqrt(1-elev*elev)*.925+up*elev*.76)
            for l in range(5 if near else 3):
                direction,side=radial(k*2.4+l*1.25)
                vec=direction*u(.14,.32)*s+up*u(-.38,.092)*s
                mid=p+vec*.5+up*.067*s
                size=side*u(.046,.087)*s
                leaves.append([[p-.03*size,p+.03*size],[mid-size,mid+size],[p+vec-.05*size,p+vec+.05*size]])
                seeds.append(shade+.35*elev+u(-.21,.39))
        if fruit and j<8:
            attach=center+V(.127,-.42,.48)*radius
            for l in range(3+j%3):
                p=attach+s*V(u(-.25,.23),u(-.67,-.402),u(.04,.295))
                m.rod(attach,p,.009,122,n=5)
                m.ball(p,(.079*s,.136*s,.07*s),125,u(),roll(u(-.54,.54)),n=9,m=6)
    strips(m,leaves,124,seeds)

def understory(m,rng):
    u=rng.uniform
    blades=[];seeds=[]
    for x,z,h in [(-.57,3.24,.62),(2.94,3.42,.44),(-.69,.02,.74),(2.69,-.05,.78),
                  (-1.4,-.48,1.14),(3.18,-.51,1.08),(-.61,4.26,.53),(2.97,4.15,.48),
                  (-1.74,-1.22,.81),(3.46,-1.18,.71)]:
        r=V(x-8 if x<1 else x+8,0,z)
        for j in range(27):
            d,b=radial(j*2.4)
            p=r+.13*d
            v=h*(d*u(.27,.84)+up*u(.21,1.03))
            a=p+.55*v+up*.146*h
            w=h*u(.031,.083)*b
            blades.append([[p-w*.12,p,p+w*.12],[a-w,a+up*.023,a+w],[p+v-w*.023,p+v,p+v+w*.023]])
            seeds.append(u(.06,.93))
        for j in range(3):
            tip=r+V(.14*sin(5*j),h*(1.13+.22*sin(4*j)),.07*cos(4*j))
            m.rod(r,tip,.007,120,n=6)
            for k in range(5):
                sign=(-1)**k
                m.ball(tip+V(.023*sign,k*.033,0),(.025,.062,.019),126,k/4,roll(-sign*.76),n=6,m=4)
    strips(m,blades,127,seeds)

def grove(m):
    rng=np.random.default_rng(693)
    u=rng.uniform
    # Interior, orchard boundary, then the far tree line and palm silhouettes.
    understory(m,rng)
    for spec in [(2.84,-2.8,2.47),(3.27,-3.37,2.98),(-2.16,-1.33,2.36),(-2.9,-1.83,2.76),(4.48,-3.7,2.73)]:
        banana(m,rng,spec[0]*2.7,*spec[1:])
    for spec in [(-2.72,-5.96,1.07,True),(3.79,-6.03,1.03,True),(-6.3,-7.14,1.27,False),
                 (7.32,-8.24,1.28,True),(-1.59,-9.38,.87,True),(3.29,-10.54,.76,True)]:
        broadleaf(m,rng,*spec)
    for i in range(10):
        broadleaf(m,rng,-12+i*2.82+u(-.66,.66),u(-19,-15),u(.87,1.45)*(.48 if i==5 or i==4 else 1.),False)
    for spec in [(-3.41,-4.44,6.54,1.0),(4.33,-5.28,6.16,-.74),(2.75,-10.75,6.1,.51),
                 (-4.74,-8.74,7.86,.57),(6.96,-11.43,7.66,-.84),(-.64,-10.59,5.56,-.49)]:
        palm(m,rng,*spec)
    for i in range(11):
        palm(m,rng,-13+i*2.91+u(-.52,.52),u(-26,-18),u(5.4,10.23)*(.44 if i==5 else 1.),u(-1.03,1.03))
    m.box(V(0,-.16,-16),(44,.263,28),128)
    for j in range(10):
        m.box(V(.45,.031,-4.67-j*.75),(15,.137,.572),129,j*.47)
    # Low terraces merging into the mountain backdrop.
    for j in range(25):
        m.ball(V(j*1.58-18,u(-.55,.43),u(-36,-28)),(u(2.2,4.43),u(3.25,6.3),3.1),130,u(),n=10,m=8)

    # Warm broken edges on the footpath and finer grass at the foot of the camera.
    blades=[];seeds=[]
    for j in range(260):
        x=u(-2,4.5)
        z=u(2.76,3.12) if j%2 else u(.18,.55)
        r=u(.008,.045)
        m.ball(V(x,.021,z),(r,r*.41,r*.68),131,u(),roll(u(-.12,.12)),n=6,m=4)
    for j in range(490):
        root=V(u(-1.8,3.8),-.013,u(2.94,5.87))
        for i in range(6):
            d,b=radial(u(0,6.29))
            p=root+.064*d
            vec=u(.09,.28)*(up+d*u(.4,1.12))
            mid=p+.52*vec+.045*up
            w=b*u(.008,.023)
            blades.append([[p-w,p+w],[mid-w,mid+w],[p+vec-.01*w,p+vec+.01*w]])
            seeds.append(u(.04,.93))
    strips(m,blades,132,seeds)
