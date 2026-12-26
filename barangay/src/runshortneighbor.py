from beats import *
from timing import cue,subs
import numpy as np,cv2 as cv,subprocess as sp,sys
from math import sin,cos,pi
from engine.core import V,roll,tilt,rot,ease,Mesh
from engine.characters import pose,CharacterSpec
from engine.scene import Scene
from engine.camera import Shot
from engine.renderer import Renderer
from safe_captions import overlay
from mango import mango,build
from bare import grove
from garden import garden
from home import house
from functools import lru_cache
cast={key:CharacterSpec(*spec) for key,spec in rows[0][-1]['cast'].items()}
starts=[x[0] for x in beats]
def index(t):return bisect.bisect_right(starts,t)-1
def sip(t,d):
    a=t-(.36 if d>0 else 0)
    return ease(54.57,55.73,a)*(1-ease(56.31,57.29,a))
def mug(t,d):
    u=sip(t,d)
    return V(.94+d*(.29+.255*u),.61+(.326 if d>0 else .389)*u,1.69-.245*u)
def anchor(t,k):
    if sec_clock>=111:
        return V(2.69 if k=='R' else 3.82,.045,-.6)
    if 49<=t<76:
        d=1 if k=='B' else -1
        p=ease(48.38 if d>0 else 49.31,51.92 if d>0 else 53.13,t)
        return V(1.41+(.94+.566*d-1.41)*ease(.40,.88,p),.023,-2.03+3.13*p)

    d=1 if k=='B' else -1
    step=ease(105,106.95,t)
    return V(.94+d*(.595+.059*step),.023,1.06+.034*d-step*1.18 if t<112 else 1.06+.034*d)
def camera(sec):
    A,B,W,t=cue(sec)
    i=index(min(t,119))
    a,who,key,act,_=beats[i]
    u=ease(a,rows[i][1],t)
    d=1 if i%2 else -1
    # frame center, span in metres, orbit and elevation. No blended frames.
    default=(.94,1.1,1.06,4.62,-8*d,5)
    cams=dict(pair=default,lot=(.94,1.38,.58,7.26,12,4),rod=(.39,1.23,1,2.18,10,4),bert=(1.49,1.18,1.08,2.24,-9,4),
       crown=(.94,1.78,-.25,9.12,-6,1),table=(.94,.83,1.71,3.93,5,21),coffee=(.94,.83,1.71,3.94,-4,21),
       saw=(.613,.54,-.24,1.86,-7,15),fall=(1.88,2.48,-.35,9.8,4,2),stump=(.94,.425,-.35,1.68,-13,28),
       build=(-.58,.67,-2.2,9.4,12,26),posts=(-.58,1.41,-2.27,9.88,-13,12),wall=(-.58,1.61,-2.27,9.39,10,8),roof=(-.54,1.88,-2.2,10.89,-10,6),
       fan=(.94,1.,1.69,2.32,9,6),phone=(1.54,1.22,1.07,2.54,8,4),
       tray=(.94,.695,1.82,2.88,-6,38),cover=(.94,.74,1.82,3.12,9,23),ice=(.94,.72,1.82,2.97,-4,28),iceclose=(.645,.676,1.82,1.25,-8,19),
       house=(.08,1.6,-.39,7.92,12,7),approach=(.94,1.,.52,5.01,-14,11),shoot=(.94,.57,-.35,1.41,-5,21),guard=(.94,.59,-.24,2.75,5,22),cart=(1.19,.93,1.61,5.84,6,9))
    x,y,z,h,az,el=cams[key]
    if key=='fall':x+=1.22*u;y-=1.57*u;el+=7*u
    elif key=='lot':h+=1.43*u;y+=.45*u;az-=12*u
    elif key=='crown':y-=.18*u;h-=.96*u
    elif key=='approach':z-=1.09*u;y-=.19*u;az+=11*u
    elif key=='cart':x+=.64*(1-u)
    elif key=='roof':h-=1.04*u;az+=14*u
    elif key=='house':x+=.44*u;y-=.44*u;h-=2.43*u
    elif key=='pair':h-=.44*u;az+=15*u*d
    else:h*=1.-.097*u;az+=u*6*d
    if key=='ice' and t>=86:
        x=1.231;y=.664;z=1.83;h=1.33-.118*u;az=-6+10*u;el=32
    if 25<=t<32:
        p=ease(27.85,30.43,t);f=ease(30,31.55,t)
        x=.53+.16*p+.74*f;y=.88+.81*p-.57*f;z=-.23-.43*f
        h=3.74-.32*ease(25,27.85,t)+5.88*p+1.88*f;az=6-23*p;el=5+6*f
    if 36<=t<49:
        if t<39:x,y,z,h,az,el=-.62,.47,-1.38,3.48-.42*u,21-6*u,25
        elif t<42:x,y,z,h,az,el=-.28,1.11+.21*u,-1.36,5.01+.43*u,7-12*u,6
        elif t<45:x,y,z,h,az,el=-.16,1.10,-.73,3.54-.26*u,4-6*u,6
        elif t<47.65:x,y,z,h,az,el=1.03,3.26,-.27,4.13+.54*u,5-5*u,14
        else:
            q=ease(47.65,49,t)
            x,y,z,h,az,el=-.52,1.93,-1.73,10.6-.6*q,8-5*q,6
    if 49<=t<54.5:
        p=ease(49,53.35,t)
        x=1.26-.32*p;y=1.18-.18*p;z=-.77+1.88*p
        h=4.21+.31*p;az=9-6*p;el=5
    elif 54.5<=t<58:
        p=ease(54.5,58,t)
        x,y,z,h,az,el=.94,1.07,1.28,4.16-.48*p,4-9*p,7
    elif 58<=t<61:
        x,y,z,h,az,el=1.17+.32*u,1.12,1.1,3.63-1.25*u,-7,5
    if A==41:x,y,z,h,az,el=-.6,1.96,-1.68,10.37-(sec-41)*.5,9,5
    if A==44:x,y,z,h,az,el=3.03,1.29,-.86,8.83,11-(sec-44)*4,6
    if A==47:x,y,z,h,az,el=.94,.86,1.69,2.54,7,17
    if A==102:x,y,z,h,az,el=.94,1.07,1.1,4.54,4,6
    if A==57.5:x,y,z,h,az,el=.38,1.14,1.1,2.29,6,4
    if A==60.5:x,y,z,h,az,el=1.51,.65,.83,1.53,8,12
    if 65<=sec<70:x,y,z,h,az,el=.94,.974,1.72,2.68,10-(sec-65)*4,12
    if 111<=sec:
        x,y,z,h,az,el=3.25,1.14,-.49,6.7-1.6*ease(112.5,115.5,sec),5,6
        if A in (111,117):x=2.71;h=2.52
        if A in (115.5,118.5):x=3.82;h=2.58
        if A==112.5:h=7.18-.98*ease(112.5,115.5,sec);y=1.36
    from travel import track
    x,y,z,h,az,el=track(sec)
    if 107<=sec<108.25:
        u=ease(107,108.25,sec)
        x,y,z,h,az,el=np.array([.94,.36,-.33,1.34,0,40])*(1-u)+np.array(track(108.25))*u
    if 108.4<sec<116:
        u=ease(110.3,114.12,sec)
        shot=np.array([1.01+2.23*u+.24*sin(pi*u),1.02+.18*u,.41+.69*sin(pi*u)-.97*u,5.94+1.68*sin(pi*u),-7+15*u,11-4*u])
        blend=ease(108.4,110.14,sec)*(1-ease(114.2,116,sec))
        x,y,z,h,az,el=shot*blend+(1-blend)*np.array(track(sec))
    if 105.48<=sec<=108.34:
        from twilight import lens
        x,y,z,h,az,el=lens(sec)
    if 108.34<sec<111.23:
        left=np.array([-.87,1.2,.53,7.18,-6,7])
        w=ease(108.34,109.18,sec)*(1-ease(109.28,111.23,sec))
        x,y,z,h,az,el=left*w+(1-w)*np.array([x,y,z,h,az,el])
    az,el=np.deg2rad([az,el])
    fov=34
    v=V(sin(az)*cos(el),sin(el),cos(az)*cos(el))
    distance=h*.5/np.tan(np.deg2rad(.5*fov))
    return np.r_[V(x,y,z)+distance*v,-v,distance,fov,0]
def world(m):
    grove(m)
    house(m,-5.51,0,-3.02,'complete')
    for j in range(8):
        m.box(V(-3.22,.48,-2.13+.35*j),(.1,.96,.204),98)
    for Y in (.25,.79):m.box(V(-3.22,Y,-.92),(.14,.085,2.75),81)
    from irrigation import bank;bank(m)
    m.box(V(.7,.008,1.64),(14,.03,2.53),92)
    # Clear the work area for the construction inserts.
def place(m,geom):
    v,f=geom
    m.v.append(v);m.i.append(f+m.count);m.count+=len(v)
@lru_cache(None)
def building(stage):
    m=Mesh()
    house(m,-.6,0,-2.4,stage)
    return m.pack()
def animate(m,sec):
    from irrigation import current;current(m,sec)
    global sec_clock
    sec_clock=sec
    A,B,W,t=cue(sec)
    i=index(min(t,119))
    a,who,key,act,_=beats[i]
    b=rows[i][1]
    s=rows[i][-1]
    def box(x,y,z,w,h,d,c,R=np.eye(3)):m.box(V(x,y,z),(w,h,d),c,R=R)
    def pole(a,b,r=.025,c=81):m.rod(V(*a),V(*b),r,c)
    def ball(p,r,c,R=np.eye(3)):m.ball(V(*p),r,c,R=R,n=12,m=7)
    if 46.3<sec<47.58:
        # The same timber door moves out of the lens as we enter.
        X=.15-1.69*ease(47,47.46,sec)
        box(X,1.4,-.81,1.075,2.15,.064,113)
        for j in (-1,1):
            for Y in (.87,1.94):box(X+j*.215,Y,-.767,.38,.89,.051,81)
        ball((X+.32,1.29,-.72),.047,115)
    if A in (41,44) or sec>=107:
        place(m,building('complete'))
        from carport import rear
        rear(m)
        for X in [1.76,4.77]:
            for Z in [-3.66,.62]:box(X,1.43,Z,.14,2.86,.14,81)
        box(3.26,2.83,-1.52,3.49,.16,4.86,84)
        box(3.26,2.7,.82,3.5,.142,.15,112)
        for j in range(17):box(1.58+.21*j,2.936,-1.52,.05,.06,4.86,84)
        box(3.26,.008,-1.52,3.44,.065,4.9,111)
        if sec>=107:
            # Teal upholstered sofa under the carport
            box(3.25,.165,-.67,2.18,.23,.794,82)
            box(3.25,.628,-.994,2.17,.91,.192,82)
            for d in [-1,1]:
                box(3.25+.468*d,.268,-.604,.925,.095,.647,105)
                box(3.25+d*.998,.427,-.656,.171,.383,.781,105)
                box(3.25+d*.998,.622,-.656,.177,.031,.781,112)
                for j in range(4):ball((3.25+d*(.12+.23*j),.855,-.884),.022,96)
            box(3.25,.424,.134,.86,.074,.49,81)
            for d in [-1,1]:
                for e in [-1,1]:box(3.25+d*.36,.22,.134+e*.173,.055,.41,.055,113)
                p=V(3.25+.263*d,.461,.147)
                m.shape(p,[.001,.098,.116,.118,.108],[0,.014,.168,.185,.19],98 if d<0 else 105,0,n=22)
                ball(p+V(0,.18,0),(.11,.008,.11),87)
                for j in range(9):
                    def edge(n):return p+V(d*(.097+.06*sin(n*pi/9)),.098+.055*cos(n*pi/9),0)
                    pole(edge(j),edge(j+1),.015,98)
            p=V(4.461,.938,.124)
            ball((4.461,.076,.124),(.22,.037,.213),82)
            pole((4.461,.06,.124),p,.036,82)
            for j in range(4):
                q=sec*11+j*pi/2
                ball(p+V(.132*cos(q),.132*sin(q),0),(.143,.069,.028),105,roll(q))
            for j in range(28):
                def rim(n):return p+V(.291*cos(n*pi/14),.291*sin(n*pi/14),.077)
                pole(rim(j),rim(j+1),.014,82)
                if j%4==0:pole(p+V(0,0,.078),rim(j),.008,82)
            ball(p+V(0,0,.089),.066,96)
            m.uniforms.update(glint={'N':0,'B':-1,'R':1}[W]*.72*abs(sin(sec*13)),burst=(.12,.32,.06))
            mango(m,.94,-.35,False)
            if sec>=107.45:
                for k in ('B' if sec<108.19 else 'RB'):perform(m,t,k,W,'nod' if A==118.5 else 'ask' if W=='R' else 'idle',t-sec+A,t-sec+B,sec)
            if sec>=111:t=111.9
        if A in (41,44):
            mango(m,.94,-.35,False)
            return
    if t>=107:
        p=V(.83,.492,-.269)
        pole(p,p+V(.031,.291,.002),.016,99)
        for j,d in enumerate([-1,1,-1]):
            ball(p+V(.115*d+.02,.219+j*.078,0),(.149,.047,.065),95 if j else 99,roll(d*(.42+.13*j+.056*sin(t*4))))
    if t>=109:
        for j in range(4):
            x=.94+(-.398 if j%2 else .398);z=-.35+(-.34 if j<2 else .34)
            h=.55*(1-ease(109+.27*j,109.39+.27*j,t))
            pole((x,h,z),(x,.517+h,z),.037,81)
            if False and 109+.27*j<=t<109.27+.27*j:
                hand=V(x,.458+h,z)
                ball(hand,.078,8)
                pole(hand,hand+V(.51,.3,-.17),.029,8)
        if t>110.15:
            for j in range(2):
                h=.21+.20*j+.63*(1-ease(110.15+.46*j,110.78+.46*j,t))
                if False and 110.15+.46*j<t<110.78+.46*j:
                    ball((1.24,h,.025),.079,8)
                    pole((1.24,h,.025),(1.86,h+.244,.074),.029,8)
                for d in [-1,1]:
                    box(.94,h,-.35+.34*d,.89,.063,.027,112)
                    box(.94+.398*d,h,-.35,.027,.063,.733,112)
def perform(m,t,k,talk,act,a,b,sec):
    def leaf(p,r,c=83):m.ball(V(*p),r,c,n=10,m=7)
    firststep=110.43 if k=='B' else 110.81
    sitstart=113.66 if k=='B' else 114.03
    u=float(np.clip((sec-firststep)/3.16,0,1))
    r=k=='R'
    X=(-.38 if r else 1.55)+(2.69+.38 if r else 3.82-1.55)*ease(0,.69,u)
    Z=(.54 if r else .34)+(.58 if r else .84)*ease(0,.28,u)-1.69*ease(.58,1,u)
    sit=ease(sitstart,sitstart+.73,sec)
    stride=ease(.0,.12,u)*(1-ease(.88,1,u))
    ph=10*pi*u
    o=V(X,.041+0,Z-.03*sit)
    if k=='B':o=o+V(.92,0,.02)*ease(59.97,60.99,sec)*(1-ease(61.62,62.57,sec))
    d=1 if k=='R' else -1
    scale=.678 if k=="R" else .648
    speaking=k==talk
    g=ease(a,a+.47,t)*(1-ease(b-.51,b,t))
    hot=g if act=='hot' and k=='B' else 0
    shrug=g if act in ('ask','shrug') and speaking else 0
    point=g if act=='point' and speaking else 0
    glance=g if act=='down' or (act=='point' and t>=60 and t<92) else -.77*g if act=='look' or act=='point' else 0
    m.still=0
    m.shrug=.84*shrug
    m.headtilt=d*(.019*sin(t*2.4)+.1*shrug)
    hands=[o+V(side*.456,.715+.33*shrug+.019*sin(t*3+side),.28) for side in [-1,1]]
    hands[(1+d)//2]+=V(d*.234*point,(.658 if glance<0 else .221)*point,.15*point)
    hands[1]+=V(.045,1.38,.195)*hot
    for j in (0,1):hands[j]+=V((j*2-1)*.075,.37,.119)*shrug
    if k=='B':
        hands[1]+=V(-.084,.068,.085)*hot*sin(t*6.2)
        if act=='call':
            hands[1]=o+V(.546,1.1+.816*g,.31)
            p=o+(hands[1]-o)*scale
            m.box(p,(.12,.228,.065),82,R=roll(-.18))
            m.ball(p+V(.006,.078,.033),.014,98)
    hands[(1-d)//2]+=V(.09*d,.26,.084)*point
    reaction=shrug if k=='B' else 0
    q=pi*3.08*(t-49+(0 if d<0 else .17))
    stride=ease(48.5 if d<0 else 49.31,49.42 if d<0 else 50.17,t)*(1-ease(51.55 if d<0 else 52.38,51.92 if d<0 else 53.13,t))
    if False:
        for j in [0,1]:hands[j]=o+V((2*j-1)*.498,.65,.15+(2*j-1)*.27*stride*cos(q))
    if 54<=t<58 and sec<57.5:
        v=t-(.36 if d<0 else 0)
        reach=ease(54.04,54.61,v)*(1-ease(57.29,57.62,v))
        j=(d+1)//2
        grip=mug(t,-d)+V(.15*d,.09,0)
        hands[j]=hands[j]*(1-reach)+(o+(grip-o)/scale)*reach
        glance=.63*reach-.44*sip(t,-d)
    first=len(m.v)
    blink=(t+.75*d)%3.74<.108
    walking=False
    feet=None
    if walking:
        feet=[]
        for e in (-1,1):
            q=pi*(t-105)*3
            walk=sin(pi*(t-105)/2)
            feet.append((o+V(.18*e,.103*walk*max(0,e*sin(q)),.217*e*walk*cos(q)),0))
    if False:
        feet=[(o+V(e*.168,.118*stride*max(0,e*sin(q)),e*.306*stride*cos(q)),0) for e in [-1,1]]
    seated=sit
    if stride:
        feet=[]
        dx=1-ease(.5,.74,u)
        for j,e in enumerate((-1,1)):
            feet.append((o+V(e*(.17+dx*.265*cos(ph)),stride*.17*max(0,e*sin(ph)),e*.265*cos(ph)*(1-2*ease(.4,.63,u)))*stride+V(.17*e*(1-stride),0,0),0))
            hands[j]=o+V(.47*e,.71+.06*abs(sin(ph)),.21-.29*e*cos(ph))
    elif seated:
        feet=[(o+V(e*.198,0,.51*seated),0) for e in [-1,1]]
    if k=='B' and sec<110.85:
        reach=ease(108.45,109,sec)*(1-ease(110.36,110.85,sec))
        hands[0]=hands[0]*(1-reach)+(o+(V(1.34,.72+.16*sin(19*sec),.03)-o)/scale)*reach
        glance=.75
    from neighborgait import gait
    o,hands,feet,Y,T,bounce,move=gait("morning" if (sec<110.53 if k=="R" else sec<109) else "sofa",k,sec,o,scale,hands,feet,.068*d,d*(.202+.062*glance+.034*sin(2*t)))
    h,H=pose(m,t,cast[k],o,bob=-.173*seated+bounce,yaw=Y,turn=T,lean=.055*move+.28*sin(pi*seated)+.035*point+.082*max(0,glance),feet=feet,nod=.265*glance+.055*sin(6*t+d)*(.92 if speaking else .22),bank=-d*(.077*point+.048*shrug+.014*sin(2*t+d)-.052*hot-.046*reaction),hands=hands,expression='blink' if blink else ('surprised' if k=='B' and (hot>.1 or reaction>.3) or t>=118 and k=='R' else 'determined' if k=='R' and act in ('ask','doubt') else 'neutral' if k=='B' and act not in ('proud','freeze') else 'smile'))
    if k=='R' and 57.5<=sec<65:
        for j in range(3):leaf(h+H@V(-.32-.031*j,.131-.27*((sec+j*.2)%1),.385),(.025,.052,.027),86)
    if k=='R':
        for j in range(-5,6):leaf(m.chest(.047*j,.92+.0046*j*j,.338-.004*j*j),.031,31)
    else:
        for d in [-1,1]:m.ball(h+H@V(d*.078,-.124,.49),(.089,.025,.023),8,R=H@roll(-d*.19))
        if hot>.5 or 59<=sec<65:
            dt=t
            for j in range(2):
                f=(dt*.86+j*.5)%1
                drop=h+H@V(.321+.054*j,.105-.314*f,.379-.043*j)
                leaf(drop,(.023,.044,.023),86)
    scale=.678 if k=="R" else .648
    offset=V(0,0,0)
    axis=m.eye-h-offset;axis/=np.linalg.norm(axis)
    for j in range(len(m.soles)-2,len(m.soles)):
        m.soles[j]=tuple(o+(q-o)*scale for q in m.soles[j])
    for v in m.v[first:]:
        xyz=v[:,:3];xyz-=(.67-.51*move)*((xyz-h)@axis)[:,None]*axis*ease(.01,.93,float(xyz[:,1].mean()))
        xyz[:]=o+(xyz-o)*scale
shot=Shot('town',0,[(u,(0,2,5),(0,2,0),40) for u in (0,1,2,3)])
shot.shadow=((.65,2.6,-5.5),12.8)
shot.spline=camera
scene=Scene(120,[shot],world,animate,tuple(cast.values()),shader=Path('creek.glsl').read_text())
scene.fps=60
r=Renderer(scene)
r.w,r.h=320,568
mark=cv.resize(cv.imread('kr.png',-1),(30,27),interpolation=cv.INTER_AREA)
alpha=mark[:,:,3:]*.69/255
@lru_cache(None)
def caption(line):
    x,y,p=overlay(line)
    h,w=p.shape[:2]
    p=p.astype(np.float32);p[:,:,:3]*=p[:,:,3:]/255.
    w,h=round(w*320/1080),round(h*568/1920)
    p=cv.resize(p,(w,h),interpolation=cv.INTER_AREA)
    return 160-w//2,386-h//2,p
def draw(t):
    now=t
    t=np.interp(now,[86.25,87.85,89.35,89.5,90.15,91.25,92.9],[105,105.5,106.43,107,107.3,107.66,108.35])
    frame=r.draw(round(t*60),still=True)
    frame=cv.LUT(frame,np.minimum(np.arange(256)*1.105+2,255).astype("uint8"))
    if 89<=now<90:
        from twilight import light
        frame=light(frame,np.interp(now,[89,89.35,89.65,90],[105.52,106.43,107.29,107.72]))
    if now<88.05 or now>=91.25:
        a=np.interp(now,[86.25,88.05,91.25,93],[105,106.99,107,108.43])
        line=next(line for b,line in reversed(subs) if b<=a)
        x,y,p=caption(line)
        region=frame[y:y+p.shape[0],x:x+p.shape[1]]
        region[:]=region*(1-p[:,:,3:]/255.)+p[:,:,2::-1]
    region=frame[67:94,274:304]
    region[:]=region*(1-alpha)+mark[:,:,:3]*alpha
    return frame
