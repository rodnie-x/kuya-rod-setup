"""Fresh episodes use one object per beat. Coordinates relative to tabletop."""
import numpy as np
from engine.core import V,rot,roll,ease
from math import sin,cos,pi
def prop(m,o,t,a,b,key):
    if key=='host':return
    u=(t-a)/(b-a)
    lift=ease(.12,.36,u)-ease(.55,.85,u)
    R=rot(.6*sin(2*pi*u))@roll(.18*lift)
    center=o+V(.14*sin(2*pi*u),.29+.22*lift,0)
    def p(x,y,z):return center+R@V(x,y,z)
    def ball(x,y,z,r,k):m.ball(p(x,y,z),r,k,R=R)
    def box(x,y,z,w,h,d,k):m.box(p(x,y,z),(w,h,d),k,R=R)
    if key=="ice":
        m.shape(o,[.25,.37,.42,.426,.40],[0,.09,.245,.267,.268],89,n=72)
        m.ball(o+V(0,.246,0),(.406,.028,.406),90)
        center=o+V(.035*sin(t*1.55),.32+.012*sin(t*3),0)
        m.ice_target=center
        R=rot(.5*sin(t*.56))@roll(.09*sin(2*t))
        # Bevel the cube with a rounded superellipsoid.
        a,b=np.meshgrid(np.linspace(-pi,pi,49),np.linspace(-pi/2,pi/2,33))
        sphere=np.stack([np.cos(b)*np.sin(a),np.sin(b),np.cos(b)*np.cos(a)],axis=-1)
        q=.17*sphere/np.sum(sphere**12,axis=-1,keepdims=True)**(1/12)
        normals=(q/.17)**11
        normals/=np.linalg.norm(normals,axis=-1,keepdims=True)
        m.add(q@R.T+center,91,n=normals@R.T,uv=q)
        box(-.09,.104,.172,.09,.016,.005,88)
        box(-.13,.07,.172,.013,.051,.005,88)
    elif key=='phone':
        box(0,.1,0,.39,.74,.07,35)
        box(0,.1,.04,.348,.64,.01,94)
        for i in range(3):box(-.06+.06*i,.06+.04*sin(9*t+i),.06,.033,.09,.01,46)
    elif key=='ball':
        ball(0,0,0,.28,32)
        for i in range(24):
            q=i*pi/12
            ball(.28*cos(q),0,.28*sin(q),.017,35)
    elif key=='fan':
        box(0,-.25,0,.45,.06,.21,83)
        box(0,-.05,0,.07,.39,.08,35)
        for i in range(3):
            q=i*2*pi/3+t*(1+lift)
            m.ball(p(.17*cos(q),.19+.17*sin(q),.06),(.19,.077,.03),86,R=R@roll(q))
        ball(0,.19,.1,.075,46)
    elif key in ('cup','water'):
        m.shape(p(0,-.28,0),[.001,.2,.254,.001],[0,.001,.44,.441],83 if key=='cup' else 86)
        ball(0,.17,0,(.224,.013,.224),87 if key=='cup' else 85)
        if key=='cup':
            for j in range(14):ball(.2+.12*sin(j*pi/13),-.04+.13*cos(j*pi/13),0,.035,83)
    elif key=='bulb':
        ball(0,.1,0,.26,46)
        for i in range(4):ball(0,-.11-.04*i,0,(.12,.043,.12),35)
        for i in range(7):
            q=i*pi/6
            ball(.39*cos(q),.1+.39*sin(q),0,.02+.025*lift,46)
    elif key=='book':
        box(0,0,0,.6,.12,.45,31)
        for d in (-1,1):box(0,d*.07,0,.62,.025,.47,32)
    else:raise ValueError(key)
