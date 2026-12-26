from engine.core import ease
import numpy as np
from travel import track
def lens(t):
    if t<105.48 or t>108.34:return track(t)
    a=np.array(track(105.48));b=np.array(track(108.34))
    wide=np.array([-.37,3.6,-1.5,11.2,1,-4])
    if t<107:
        return a+(wide-a)*ease(105.48,106.43,t)
    return wide+(b-wide)*ease(107.29,108.34,t)
def light(frame,t):
    return frame
import cv2 as cv
yy,xx=np.mgrid[:568,:320].astype('f')
def light(frame,t):
    dusk=ease(105.52,106.51,t)
    morning=ease(106.89,107.72,t)
    night=dusk*(1-morning)
    gold=np.sin(np.pi*dusk)*.88+np.sin(np.pi*morning)*.76
    lum=cv.cvtColor(frame,cv.COLOR_BGR2GRAY).astype('f')/255
    f=frame.astype('f')
    f=f*(1-.57*gold)+gold*(lum[:,:,None]*[54,129,198]+[2,7,16])
    f=f*(1-night)+night*(lum[:,:,None]*[90,42,19]+[18,6,3])
    if 106.43<=t<=107.29:
        lit=ease(106.43,106.54,t)*(1-ease(107.11,107.29,t))
        mask=np.zeros_like(lum)
        for x in [64,88,112]:
            for y in [344,376]:mask[y:y+29,x:x+21]=1
        f+=lit*(mask+.59*cv.GaussianBlur(mask,(0,0),12))[:,:,None]*[29,108,151]
        x=133+91*(t-106.43);y=51-21*np.sin(3*(t-106.43))
        r=(xx-x)**2+(yy-y)**2
        moon=np.clip((272-r)/27,0,1)*np.clip((((xx-x-7)**2+(yy-y+4)**2)-200)/24,0,1)
        f+=lit*(moon+.36*np.exp(-r/1100))[:,:,None]*[191,194,192]
        rng=np.random.default_rng(12)
        for j in range(43):
            X,Y=rng.integers(103,280),rng.integers(1,96)
            f[Y:Y+2,X:X+2]+=lit*(79+42*np.sin(t*8+j))
    return np.clip(f,0,255).astype('uint8')
