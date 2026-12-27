from engine.characters import CharacterSpec as C, pose
from engine.camera import Shot
from engine.scene import Scene
from engine.renderer import Renderer
from engine.core import V,rot
from pathlib import Path
import numpy as np,cv2 as cv
from math import *
from safe_captions import overlay
def ease(t,a,b):
 q=min(1,max(0,(t-a)/(b-a)));return q*q*(3-2*q)
def grade(f):
    x=f.astype(np.float32)/255
    l=x@np.array([.114,.587,.299],np.float32)
    x=l[...,None]+(x-l[...,None])*1.02
    x=np.clip(x,0,1)
    x=x+.16*x*(1-x)*(1-x)*2+.05*x*(1-x)*(2*x-1)
    x*=np.array([.992,1.0,1.008],np.float32)
    x=np.clip(x,0,1)
    soft=cv.GaussianBlur(x,(0,0),1.1)
    x=np.clip(x+.35*(x-soft),0,1)
    return (x*255+.5).astype(np.uint8)
cv.setNumThreads(1)
logo=cv.resize(cv.imread('kr.png',-1),(30,27),interpolation=cv.INTER_AREA)
def subtitle(s):
 p=overlay(s)[2];return cv.resize(p,None,fx=.296,fy=.296,interpolation=cv.INTER_AREA)[:,:,[2,1,0,3]]
from greenery import grow
rod=C("Kuya Rod","swept","#ecac79","#388570","#fff6e5","#151325")

def world(m):
    grow(m)
    m.box(V(0,-.09,0),(35,.18,30),150)

def act(m,t):
    m.headtilt=m.shrug=0
    m.still=1
    m.uniforms['glint']=0.
    wave=ease(t,.55,1.2)*(1-ease(t,2.15,2.8))
    hand=V(.58+.23*wave+.12*wave*sin(10*t),.68+.69*wave,.24)
    pose(m,t,rod,V(0,.003,0),yaw=.1,turn=-.1,nod=.12*sin(pi*ease(t,0,.6)),
         hands=[V(-.58,.69,.18),hand],feet=[(V(d*.18,.003,0),0) for d in (-1,1)],
         expression='blink' if 1.85<t<1.96 else 'smile')

def camera(t):
    r=(5.2-.45*ease(t,0,3))*.5/tan(radians(17))
    return np.r_[V(0,1.14,r),V(0,0,-1),r,34,0]

shot=Shot('garden',0,[(u,(0,1.4,5),(0,1.4,0),34) for u in range(4)])
shot.shadow=((0,1,0),13)
shot.spline=camera
scene=Scene(3,[shot],world,act,(rod,),shader=Path('creek.glsl').read_text())
scene.fps=20
renderer=Renderer(scene)
renderer.w,renderer.h=320,568
p=subtitle('Kumusta, kapitbahay!')
for i in range(60):
    frame=grade(renderer.draw(i,still=True))
    for x,y,img,opacity in [(160-p.shape[1]//2,435-p.shape[0]//2,p,1),(247,129,logo,.69)]:
        q=frame[y:y+img.shape[0],x:x+img.shape[1]]
        a=img[:,:,3:]*opacity/255
        q[:]=q*(1-a)+img[:,:,:3]*a
    cv.imwrite(f'{i:03}.png',frame)
