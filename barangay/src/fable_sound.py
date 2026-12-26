"""Original outdoor ambience and object sounds. No dialogue or transition sounds."""
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io.wavfile import write
sr=32000
rng=np.random.default_rng(4305)
rand=rng.uniform
bus=np.zeros((120*sr,2),np.float64)
def clock(d):return np.arange(round(sr*d))/sr
def noise(t,lo,hi):
    z=sosfilt(butter(3,[lo,hi],btype='band',fs=sr,output='sos'),rng.standard_normal(len(t)))
    return z/(z.std()+.000001)
def add(a,s,pan=0):
    start=round(sr*a)
    v=s[:len(bus)-start]
    env=np.minimum(1,np.minimum(np.arange(len(v)),np.arange(len(v))[::-1])/58)
    bus[start:start+len(v)]+=np.outer(v*env,np.sqrt([1-pan,1+pan]))
def wave(t,f):return np.sin(2*np.pi*np.cumsum(f+t*0)/sr)
def thud(a,level=1,pan=0,f=127):
    t=clock(.54)
    add(a,level*(.097*wave(t,f*np.exp(-.5*t))*np.exp(-20*t)+.041*noise(t,260,2400)*np.exp(-48*t)+.044*wave(t,2.64*f)*np.exp(-37*t)),pan)
def china(a,level,pan):
    t=clock(.61)
    s=sum(wave(t,f)*np.exp(-r*t)*v for f,r,v in [(1270,13,.036),(2800,19,.041),(4138,9,.015),(322,25,.043)])
    add(a,level*s,pan)
    thud(a,level*.44,pan,291)
# Low irregular rustling from either side of the road.
for i in range(41):
    t=clock(6.2)
    add(i*2.94,(noise(t,110,431)*.0052+noise(t,723,3721)*.0032)*np.sin(np.pi*t/6.2)**1.45*rand(.53,1.17),(-1)**i*.66)
# Short calls from the canopy.
for a in [.9,4.7,9.9,15.46,17.6,21,23.35,31.51,34.83,39.56,45.78,47.82,52.48,56.54,59.1,65,70,73.8,81.17,84.3,86.71,90.35,95.13,99.27,103,106.63,110.19,117.74,119.15]:
    side=rand(-.8,.8)
    base=rand(1760,3110)
    for j in range(rng.integers(2,5)):
        dur=rand(.085,.19)
        t=clock(dur);u=t/dur
        f=base*(.92+.224*np.sin(4*u)+rand(-.18,.28)*u+.02*np.sin(47*u))
        add(a,rand(.006,.021)*np.sin(np.pi*u)**1.74*(wave(t,f)+.13*wave(t,2*f)),side)
        a+=dur+rand(.036,.11)
for a in [20.45,21.53,57.29,57.65]:
    china(a,.9,(-1 if a in (20.45,57.29) else 1)*.24)
    china(a+.148,.42,.08)
# Saw blade reverses at each travel limit. Timber snaps separately.
t=clock(4)
u=abs(np.cos(13*(25+t)))
add(0,(.027*noise(t,630,3510)+.009*noise(t,250,607)+.013*wave(t,782+110*u))*u**2*(.74+.22*wave(t,117+57*u)),-.2)
for a in [29.13,29.7,30.3,30.47,30.95,31.18,31.32]:
    thud(a-25,rand(.59,1.1),.14,rand(90,222))
    t=clock(.31);add(a-25,.045*noise(t,457,2310)*np.exp(-19*t))
t=clock(2.82)
add(4.13,np.sin(np.pi*t/2.82)**1.6*(.028*noise(t,434,3422)+.021*wave(t,179-33*t+18*np.sin(27*t))**3),.22)
thud(6.395,2.26,.46,58)
t=clock(1.16)
add(6.39,(.065*noise(t,57,198)+.051*noise(t,619,3891))*np.exp(-4*t),.39)
for a in [38.1,41.31,42.88,43.32,43.91,44.56,45.58,46.32,47.05]:
    thud(a-8,rand(.72,1.05),rand(-.36,.36),rand(140,212))
# Motor, fan blades and a phone button.
t=clock(11)
w=np.minimum(1,np.minimum(t*4,(11-t)*3))*(.32+.33*(t>1)+.35*(t>2))
add(67,w*(.013*noise(t,86,431)+.014*wave(t,113.2)+.006*wave(t,226.4)+.007*noise(t,302,1149))*(.91+.17*wave(t,5.73)))
for a in [67,68,69]:thud(a,.66,.22,480)
for a,d in [(76.978,-.3),(78,.3)]:china(a+5,1.37,d)
thud(86.5,.98,-.27,183)
for a in [109.26,109.44,109.62,109.8,110.19,110.51,110.79]:thud(a,.93,rand(-.12,.12),rand(116,220))
for a in [47.19,48.94]:
    t=clock(.86)
    add(a,(.026*noise(t,620,2855)+.012*wave(t,410+287*t+25*np.sin(57*t)))*np.sin(t*3.65))
    china(a+.1,.36,0)
thud(54.52,.6,-.3,88)
thud(54.86,.58,.3,97)
china(115.71,.77,.1)
for a in [49.2,49.62,49.92,50.17,50.51,50.87,51.24,51.58,51.93,52.27,52.62]:thud(a+1,.37,.08,108)
thud(53.83,.84,.12,84)
bus[:1600]*=np.linspace(0,1,1600)[:,None]
bus[-6400:]*=np.linspace(1,0,6400)[:,None]
print(np.max(abs(bus)),np.std(bus))
write('fable.wav',sr,np.float32(np.tanh(bus*2.54)))
