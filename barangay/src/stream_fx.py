import json,numpy as np
from scipy.io.wavfile import write
from scipy.signal import butter,sosfilt
p=json.load(open('plan.json'))
sr=24000
rng=np.random.default_rng(44)
n=sr*p['seconds']
t=np.arange(n)/sr
wave=sosfilt(butter(3,[350,4300],fs=sr,btype='bandpass',output='sos'),rng.normal(size=n))*.016*(1+.16*np.sin(4*t))
def sound(start,f,h,d):
    a=int(start*sr)
    u=t[:len(wave[a:a+int(d*sr)])]
    wave[a:a+len(u)]+=h*np.sin(6.283*u*f*(1-.23*u/d))*np.exp(-5*u/d)
for a in np.arange(.1,p['seconds'],.625):
    sound(a,183,.052,.22)
    sound(a+.05,640,.019,.15)
for a,w,c,act,line in p['shots']:
    if act in ['fit','fix','test','light','offer','find']:
        sound(a+.12,520,.14,.24)
        sound(a+.21,265,.12,.18)
    if act=='pour':
        for i in range(34):sound(a+1+i*.04,rng.uniform(400,1100),.045,.1)
write('effects.wav',sr,(wave*np.minimum(1,(t[-1]-t)*4)).astype('f'))
