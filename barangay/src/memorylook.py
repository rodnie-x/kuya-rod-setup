from safe_captions import font,Image,ImageDraw
import numpy as np,cv2 as cv
from engine.core import ease
from functools import lru_cache
@lru_cache(None)
def badge(past):
    txt='Bago pinutol ang mangga' if past else 'Ngayon'
    face=font(47)
    w=int(face.getlength(txt))+116
    img=Image.new('RGBA',(w,100))
    pen=ImageDraw.Draw(img)
    pen.rounded_rectangle((2,2,w-3,97),46,fill=(59,34,24,225) if past else (12,52,49,228),outline='#FFE6AB' if past else '#BAEBDD',width=4)
    pen.ellipse((32,40,52,60),fill='#FFCA65' if past else '#98EBC8')
    pen.text((72,46),txt,font=face,fill='#FFF9EA',anchor='lm')
    return np.asarray(img.resize((round(w*.31),31),Image.Resampling.LANCZOS))
y,x=np.mgrid[:568,:320]
edge=np.clip(((y-280)/320)**2+((x-160)/220)**2,0,1).astype('f')
def style(f,t):
    past=t<102
    if 94<=t<102:
        grey=cv.cvtColor(f,cv.COLOR_BGR2GRAY)[:,:,None]
        tint=(f*.62+grey*.38)*[.70,.92,1.08]+[12,14,23]
        f[:]=np.clip(tint*(1-.21*edge[:,:,None]),0,255)
    a=ease(93.65,94,t) if past else 1-ease(104.4,105,t)
    if a:
        p=badge(past)
        target=f[72:103,24:24+p.shape[1]]
        alpha=p[:,:,3:]/255*a
        target[:]=target*(1-alpha)+p[:,:,2::-1]*alpha
