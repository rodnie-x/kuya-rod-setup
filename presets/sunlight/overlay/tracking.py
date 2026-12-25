import numpy as np
from engine.core import Mesh
from scipy.interpolate import CubicSpline,PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from camera_path import orbit

def follow(animate):
    times=np.linspace(0,14.999,151)
    targets=[]
    for t in times:
        mesh=Mesh()
        mesh.uniforms={}
        mesh.eye=np.array([0.,3.,5.])
        animate(mesh,t)
        targets.append([mesh.head_target,mesh.ice_target])
    track=CubicSpline(times,gaussian_filter1d(targets,2.3,axis=0))
    # time, ice attention, camera distance, azimuth, elevation, headroom offset
    beats=np.array([
        [0,0,4.95,-7,.10,.19],[1.1,0,4.45,-3,.12,.20],
        [2.35,.065,4.68,4,.31,.14],[3.2,.065,4.72,6,.31,.14],
        [4.65,0,4.12,3,.13,.20],[5.94,0,3.62,-1,.06,.18],
        [6.38,0,3.64,-2,.06,.18],[8,1,2.24,-9,1.05,.17],
        [9.8,1,2.13,4,1.09,.17],[10.26,1,2.26,6,1.04,.17],
        [11.84,0,4.53,3,.14,.22],[12.65,0,4.36,1,.12,.22],
        [14.45,0,3.48,-3,.05,.16],[15,0,3.46,-3,.05,.16]])
    moves=PchipInterpolator(beats[:,0],beats[:,1:])
    def camera(t):
        head,ice=track(t)
        head=.62*head+.38*np.array([-.174,2.85,.082])
        w,r,angle,height,offset=moves(t)
        target=(1-w)*head+w*ice
        target[1]-=offset
        return orbit([angle,r,height,*target,40,0])
    return camera


def episode_camera():
    """Follow the beat's head and prop using the production shot schedule."""
    from direction import seq, cuts
    from engine.core import ease
    import json
    from pathlib import Path
    cards = json.loads(Path('cards').read_text())
    starts = [row[0] for row in cards]
    keys = []
    for i, (start, mode) in enumerate(seq):
        prop = mode in 'PXB'
        for fraction in (.24, .76):
            keys.append([start+(cuts[i+1]-start)*fraction, float(prop),
                         {'F':3.65,'H':4.45,'P':3.65,'X':3.18}.get(mode,4.95),
                         6*np.sin(i*1.7+fraction), 1.0 if prop else .13])
    keys = np.array(keys)
    moves = PchipInterpolator(keys[:,0], keys[:,1:])
    def camera(t):
        j = max(0,min(len(cards)-2,np.searchsorted(starts,t,side='right')-1))
        u = (t-starts[j])/(starts[j+1]-starts[j])
        w,r,angle,height = moves(np.clip(t,keys[0,0],keys[-1,0]))
        if cards[j][3]=='ice':
            target = np.array([.255+.035*np.sin(t*1.55),1.79,.925])
        else:
            lift = ease(.12,.36,u)-ease(.55,.85,u)
            target = np.array([.255+.14*np.sin(2*np.pi*u),1.80+.22*lift,.925])
        head = np.array([-.174,2.66,.12])
        return orbit([angle,r,height,*((1-w)*head+w*target),40,0])
    return camera
