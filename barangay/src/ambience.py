"""Free fallback using only procedural sound effects on the edited timeline."""
from replay import cuts,clock
from fable_sound import bus,sr,np,write
t=np.arange(round(105.25*sr))/sr
source=t+3.11*((t>=33.8)&(t<88.10))
idx=np.interp(source,cuts,clock)*sr
audio=np.column_stack([np.interp(idx,np.arange(len(bus)),x) for x in bus.T])
gain=np.interp(t,[0,.1,33.75,33.8,33.85,88,88.1,91.21,91.3,105.15,105.25],[0,1,1,0,1,1,0,0,1,1,0])
write('effects.wav',sr,(np.tanh(audio*2.54)*gain[:,None]*.5).astype('f'))
