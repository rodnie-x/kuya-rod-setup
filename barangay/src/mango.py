"""A mango tree and the stump left from its trunk, built at the same coordinates."""
import numpy as np
from math import pi, sin, cos
from functools import lru_cache
from engine.core import Mesh,V,unit,align,rot,roll,tilt

def limb(m,points,radii,kind=108,sides=13):
    pts=np.asarray(points)
    a=np.linspace(0,2*pi,sides)[None,:]
    tangent=unit(np.gradient(pts,axis=0))
    # Carry a cross section down a taper without flipping at a bend.
    axes=[]
    x=align(tangent[0])[:,0]
    for y in tangent:
        x=unit(x-y*(x@y))
        axes.append(x)
    axes=np.array(axes)
    phase=a+np.arange(len(pts))[:,None]*.025
    n=axes[:,None,:]*np.sin(phase)[:,:,None]+np.cross(axes,tangent)[:,None,:]*np.cos(phase)[:,:,None]
    r=np.asarray(radii)[:,None]*(1+.046*np.sin(phase*5)+.037*np.sin(phase*8+.36))
    xyz=pts[:,None,:]+r[:,:,None]*n
    m.add(xyz,kind,n=n)
    return xyz[-1]

def bark(m):
    for j in range(8):
        a=j*2.4
        d=V(sin(a),0,cos(a))
        side=V(-cos(a),0,sin(a))
        limb(m,[d*.11+V(0,.35,0),d*.218+V(0,.147,0),d*.33+side*.056+V(0,.052,0),d*(.51+.071*sin(a*7))-side*.035+V(0,-.015,0)],[.044,.078,.051,.015],104)
    return limb(m,[V(0,-.07,0),V(0,.087,0),V(-.008,.24,0),V(0,.4,0),V(0,.51,0)],[.321,.286,.232,.217,.213],104,57)

def leaves(m,tips,rng):
    # Folded, arching leaves radiate around each shoot. The mesh shares no
    # vertices between leaves, allowing a different tint and angle per leaf.
    count=7
    tips=np.array(tips)
    n=len(tips)*count
    rand=lambda a,b:rng.uniform(a,b,(n,1))
    phi=np.tile(np.arange(count),len(tips))[:,None]*2.4+rand(-.55,.55)
    base=np.repeat(tips,count,axis=0)
    d=np.hstack((np.cos(phi),rand(-.4,.64),np.sin(phi)))
    length=rand(.169,.36)
    lateral=np.hstack((-np.sin(phi),rand(-.5,.5),np.cos(phi)))
    rise=rand(.025,.098)
    droop=rand(.094,.298)
    width=rand(.039,.078)
    c=np.zeros((n,5,3,3))
    for i,t in enumerate([0,.23,.51,.78,1.]):
        center=base+d*length*t+V(0,1,0)*(rise*sin(pi*t)-droop*t*t)
        side=lateral*width*(.015+sin(pi*t)**.85)
        c[:,i,0,:]=center-side
        c[:,i,2,:]=center+side
        c[:,i,1,:]=center+V(0,1,0)*(.015*sin(t*pi))
    normal=unit(np.cross(np.gradient(c,axis=2),np.gradient(c,axis=1)))
    normal=np.where(normal[:,:,:,1:2]<0,-normal,normal)
    data=np.zeros((n,5,3,11),'f4')
    data[:,:,:,:3]=c
    data[:,:,:,3:6]=normal
    data[:,:,:,6]=np.array([-1,0,1])
    data[:,:,:,7]=np.linspace(0,1,5)[None,:,None]
    data[:,:,:,9]=109
    data[:,:,:,10]=rand(0,1)[:,:,None]
    from engine.core import triangles
    m.v.append(data.reshape(-1,11))
    m.i.append((triangles(5,3)[None,:]+15*np.arange(n,dtype='i4')[:,None]+m.count).ravel())
    m.count+=n*15

@lru_cache(None)
def build(mature,x,z):
    rng=np.random.default_rng(196)
    rnd=rng.uniform
    m=Mesh()
    rim=bark(m)
    if not mature:
        rings=np.stack([rim, rim*V(.95,1,.95)+V(0,.006,0),rim*V(.002,1,.002)+V(0,.006,0)])
        m.add(rings,103,n=np.broadcast_to(V(0,1,0),rings.shape))
    else:
        limb(m,[V(0,.48,0),V(0,.63,0),V(.052,1.07,0),V(.084,1.56,.025),V(-.05,2.04,.064),V(-.202,2.63,.045),V(-.17,3.4,.088),V(-.08,4.34,0)],
             [.217,.209,.19,.181,.172,.126,.098,.036],104,37)
        shoots=[]
        for i in range(16):
            a=i*2.4+.21
            radius=1.47-.009*i-.008*max(0,i-6)**2+rnd(-.121,.061)
            height=3.16+i*.128+rnd(-.14,.14)+.115*cos(3*a)
            start=V(.066 if i<5 else -.14,1.71+.126*i,.028)
            direction=V(cos(a),0,sin(a))
            cross=V(-sin(a),0,cos(a))
            tip=direction*radius+V(-.095,0,0)+V(0,height,0)
            joint=start*.56+tip*.44+cross*rnd(-.24,.24)+V(0,-.163,0)
            bend=joint*.49+tip*.51+cross*rnd(-.2,.2)+V(0,.085,0)
            limb(m,[start,joint,bend,tip],[.127-i*.004,.081,.055,.029])
            for j in range(7):
                q=2.4*j+i
                branch=tip+V(.44*cos(q),rnd(-.31,.54),.401*sin(q))
                twig=branch*.49+tip*.51+V(.071,.081,-.035)
                limb(m,[bend if j%2 else tip,twig,branch],[.033,.022,.008],108,8)
                for h in range(5):
                    p=branch+V(.248*cos(h*2.4+q),rnd(-.21,.23),.236*sin(h*2.4+q))
                    limb(m,[branch,p],[.011,.004],108,6)
                    shoots.append(p)
            if i<7:
                stem=tip+V(.09,.02,.31)
                limb(m,[tip,stem],[.031,.012])
                for j in range(1+i%3):
                    p=stem+V(.112*(j-.5),-rnd(.42,.69),.071*j)
                    limb(m,[stem,p],[.009,.004],108,7)
                    m.shape(p,[.001,.041,.066,.068,.055,.026,.002],[-.208,-.184,-.13,-.082,-.03,-.008,.001],110,rnd(0.,1.),roll(rnd(-.47,.43)),17,.85)
        leaves(m,shoots,rng)
    v,f=m.pack()
    v[:,:3]+=V(x,0,z)
    return v,f

def mango(m,x,z,mature):
    v,f=build(mature,x,z)
    m.v.append(v)
    m.i.append(f+m.count)
    m.count+=len(v)
