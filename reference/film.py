import os
from scene import *
from engine.renderer import Renderer
import cv2,time,sys,subprocess,re
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
cv2.setNumThreads(1)
scene.fps=60
r=Renderer(scene)
r.w,r.h=1080,1920
def sec(s):
 h,m,s=s.replace(',','.').split(':');return 3600*int(h)+60*int(m)+float(s)
subs=[(sec(a),sec(b),s) for a,b,s in re.findall(r'(\S+) --> (\S+)\n([^\n]+)',open('captions.srt').read())]
def font(n):
 f=ImageFont.truetype(__import__('pathlib').Path(__import__('engine').__file__).parent/'fonts/Fredoka.ttf',n);f.set_variation_by_name('Bold');return f
@lru_cache(240)
def cap(s,head):
 im=Image.new('RGBA',(1080,280));d=ImageDraw.Draw(im);f=font(54 if head else 80)
 rows=['']
 for word in s.split():
  line=(rows[-1]+' '+word).strip()
  if f.getlength(line)>948:rows.append(word)
  else:rows[-1]=line
 for k,l in enumerate(rows):
  d.text((540,130+(k-(len(rows)-1)/2)*90),l,font=f,anchor='mm',fill='#ffe374' if k==0 or head else 'white',stroke_width=10,stroke_fill='#151028')
 m=np.array(im);y,x=np.where(m[:,:,3]>0);return cv2.boundingRect(m[:,:,3]),m[:,:,2::-1].copy(),m[:,:,3].copy()
def add(img,y,s,head=False):
 (x,b,w,h),c,alpha=cap(s,head);q=img[y+b:y+b+h,x:x+w];cv2.copyTo(c[b:b+h,x:x+w],alpha[b:b+h,x:x+w],q)
from items import key
from camera_path import orbit
curve=key([[111,4,3.58,.2,-.16,2.62,.02,40,0],[112,3,3.58,.19,-.17,2.65,.03,40,0],[113.08,-3,3.83,.28,-.13,2.54,.13,40,0],[114.78,-12,2.37,.69,.26,1.98,.9,39,-2],[115.9,-7,2.15,.41,.27,2.1,.94,39,0],[117.17,3,1.77,.15,.27,2.17,.93,38,0],[119.52,11,1.52,.09,.255,2.18,.93,37,0],[120.31,7,1.9,.5,.255,2.06,.92,39,0],[121.58,-5,3.64,.21,-.12,2.57,.1,40,0],[123.05,-8,3.94,.29,-.06,2.39,.29,41,0],[124.1,0,3.26,.47,.2,2.19,.74,41,0],[125.21,-7,2.65,.53,.17,1.996,1.01,40,-2],[126.25,-3,2.63,.54,.17,2.02,1,40,0],[127.58,6,2.65,.47,.17,2.06,1,41,2],[128.55,11,2.3,.76,.25,2.03,.92,40,0],[129.62,2,1.62,1.37,.25,1.935,.92,39,0],[130.44,-8,1.78,1.17,.235,1.965,.94,40,0],[131.39,1,3.08,.07,-.17,2.82,.01,40,-1],[132.51,0,3.16,.12,-.17,2.79,.02,40,0]])
inserts=[(79.16,84.31),(147.85,152.22),(191.6,195.77),(198.59,204.72),(247.25,250.78),(277.09,281.35)]
def camera(t):
 if os.path.exists("plan.json"):return path(t)
 if 112<=t<132.47:return orbit(curve(t))
 for a,b in inserts:
  if a<=t<b:
   u=(t-a)/(b-a);q=ease(0,1,u)
   params={79:[-19+44*q,1.55-.55*q,1.84+.22*q,.205,2.047,.928,41,0],147:[-18+32*q,2.15-.7*q,.44-.22*q,.164,1.963,.931,40,0],191:[-16+24*q,1.24+.39*q,1.54-.53*q,.255,1.962,.925,40,0],198:[18-30*q,1.94+.37*q,.39+.53*q,.255,1.97,.925,38,0],247:[-22+24*q,1.93+.66*q,.06+.23*q,.255,1.97,.707,40,0],277:[11-13*q,2.64+1.27*q,.46-.23*q,.164-.26*q,1.93+.67*q,.93-.84*q,41,0]}
   return orbit(params[int(a)])
 return path(t)
for shot in shots:shot.spline=camera
mark=cv2.resize(cv2.imread('kr.png',cv2.IMREAD_UNCHANGED),(102,92),interpolation=cv2.INTER_AREA)
alpha=mark[:,:,3:4].astype('f')*(.67/255)
ink=mark[:,:,:3]*alpha
mobile = os.path.exists('episode.json')
if mobile:
 from safe_captions import paint, LOGO_XY
def draw(t):
 im=r.draw(round(t*60),still=True)
 if im.shape[1]!=1080:im=cv2.resize(im,(1080,1920))
 for a,b,line in subs:
  if a<=t<b:
   if mobile:paint(im,line)
   else:add(im,1514,line)
   break
 x,y=LOGO_XY if mobile else (42,1287)
 patch=im[y:y+mark.shape[0],x:x+mark.shape[1]]
 patch[:]=np.rint(ink+patch*(1-alpha))
 return im
