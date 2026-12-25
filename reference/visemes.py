import json,numpy as np,subprocess
from scipy.ndimage import gaussian_filter1d
w=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','voice.wav','-ar','12000','-ac','1','-f','s16le','-']),'i2').astype(float)[:3600000]/32768
p=json.load(open('phones.json'))
# (jaw, width, teeth, tongue)
rest=(0,.101,0,0)
shapes={'a':(.95,.119,.21,.38),'e':(.53,.146,.52,.16),'i':(.27,.151,.8,.1),'o':(.77,.076,.07,.23),'u':(.43,.056,0,.02),'w':(.32,.061,0,.02),'y':(.29,.14,.57,.15)}
for keys,v in [('bmp',(0,.117,0,0)),('fv',(.17,.117,.94,0)),('szjx',(.20,.131,.92,0)),('tdnrl',(.335,.119,.39,.96)),('kgqh',(.47,.115,.33,.29))]:
 for k in keys:shapes[k]=v
t=np.arange(18000)/60.
w=np.pad(w,(0,3600000-len(w)))
energy=gaussian_filter1d(np.mean(w.reshape(-1,200)**2,axis=1)**.5,.7)
if __import__("os").path.exists("silent"):energy[:]=.12
motion=np.tile(rest,(18000,1))
closed=np.zeros(len(t),bool)
for i,(word,c,start,end,prob) in enumerate(p):
 prev=p[i-1][3] if i else 0
 nxt=p[i+1][2] if i<len(p)-1 else 300
 a=start-min(.057,(start-prev)*.46)-.022
 b=end+min(.083,(nxt-end)*.54)-.022
 key=c
 if c=='n' and i+1<len(p) and p[i+1][1]=='g':key='g'
 if c in 'bmp':
  a=min(a,start-.062);b=max(b,start+.015)
  closed[(t>=a)&(t<b)]=True
 motion[(t>=a)&(t<b)]=shapes.get(key,rest)
motion[closed]=shapes['b']
motion=gaussian_filter1d(motion,1.13,axis=0)
motion[:,0]*=np.clip(.72+energy*1.8,.72,1.12)
motion[closed,0]=0
motion[closed,2:]=0
motion[energy<.004,:]=rest
for a,j,k,_ in json.load(open('cards')):
 if k=='SANDALI':motion[(t>=a)&(t<a+1.2)]=rest
np.save('lips.npy',motion.astype('f4'))
print(len(p),np.mean(closed),len(motion),np.percentile(motion[:,0],[0,25,50,75,99]))
