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
from cleared import grove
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
    if sec<2.4:
        u=ease(0,2.4,sec)
        x,y,z,h,az,el=np.array([-.19,1.95,-.55,9.78,6,5])*(1-u)+u*np.array(track(sec))
    az,el=np.deg2rad([az,el])
    fov=34
    v=V(sin(az)*cos(el),sin(el),cos(az)*cos(el))
    distance=h*.5/np.tan(np.deg2rad(.5*fov))
    return np.r_[V(x,y,z)+distance*v,-v,distance,fov,0]
def world(m):
    grove(m)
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
            box(3.25,.424,.134,1.14,.074,.49,81)
            for d in [-1,1]:
                for e in [-1,1]:box(3.25+d*.474,.22,.134+e*.173,.055,.41,.055,113)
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
            if sec>=111:
                for d in [-1,1]:
                    for e in [-1,1]:box(.94+d*.398,.26,-.35+.34*e,.074,.52,.074,81)
                    for Y in (.21,.41):
                        box(.94,Y,-.35+.34*d,.89,.063,.027,112)
                        box(.94+.398*d,Y,-.35,.027,.063,.733,112)
                ball((.83,.75,-.27),(.15,.05,.065),95)
                for k in 'RB':perform(m,t,k,W,'nod' if A==118.5 else 'ask' if W=='R' else 'idle',t-sec+A,t-sec+B,sec)
            if sec>=111:return
        if A in (41,44):
            mango(m,.94,-.35,False)
            return
    if 49<=t<76:
        for d in (-1,1):
            x=.94+d*(.566+(.62*(1-ease(52.34,53.67,sec)) if 50<=sec<54 else 0))
            box(x,.194,1.06,.653,.115,.51,113)
            box(x,.61,.818,.66,.81,.103,105)
            for e in [-1,1]:
                box(x+e*.293,.52,.82,.058,1.02,.118,81)
                box(x+e*.29,.109,1.25,.042,.19,.055,81)
            if 60.5<=sec<62:
                for j in range(11):
                    ball((x+.21*sin(53*j),.96-.14*((sec+j*.27)%1),.878),(.017,.039,.017),86)
        # Open front doorway, plank floor and a louvred window facing the garden.
        for j in range(32):box(.93,-.018,-.94+.235*j,7.8,.073,.232,81 if j%4 else 113)
        for x,w in [(-2.09,2.18),(.69,.32),(3.51,3.08)]:
            box(x,1.75,-1.14,w,3.5,.18,112)
        for y,h in [(.405,.81),(2.93,1.14)]:box(-.235,y,-1.14,1.54,h,.18,112)
        box(1.41,2.91,-1.14,1.14,1.18,.18,112)
        for x in [-1.02,.535,.83,1.99]:
            box(x,1.21,-1.024,.108,2.42,.17,113)
        for y in [.81,2.34]:box(-.235,y,-.984,1.73,.107,.24,81)
        for x in [-.54,-.01]:box(x,1.58,-1.1,.046,1.49,.055,81)
        box(-.235,1.58,-1.1,1.58,.049,.06,81)
        for d in [-1,1]:
            for j in range(7):
                box(-.235+d*(.676+.037*j),1.61,-.887+.03*cos(j*3),.049,1.64,.06,105)
        box(.56,2.39,-1.01,3.23,.13,.17,113)
        for j in range(5):box(.6,2.58+.172*j,-1.039,8,.017,.025,81)
        for x in [-1.28,2.85]:
            box(x,1.77,.74,.13,3.55,3.65,105)
            for y in [.13,.76,2.6]:box(x, y,.74,.18,.086,3.65,113)
        # Panel door swings shut behind the second character.
        R=rot(1.56*(1-ease(51.65,52.83,t)))
        origin=V(.87,.02,-1.095)
        def panel(x,y,z,w,h,d,col):box(*(origin+R@V(x,y,z)),w,h,d,col,R)
        panel(.545,1.14,0,1.09,2.28,.072,113)
        for x in [.284,.797]:
            for y in [.585,1.692]:
                panel(x,y,.044,.441,.972,.04,81)
                panel(x,y,.076,.37,.89,.04,113)
        ball(origin+R@V(.968,1.04,.134),.063,115)
        box(.94,.026,1.33,2.09,.004,1.65,82)
        for j in range(8):box(.94,.031,.56+.046*j,2.06,.002,.012,112)
        for d in [-1,1]:
            box(.94+d*.593,.031,1.329,.03,.003,1.56,112)
        box(.74,3.49,.87,4.28,.08,4.13,112)
        # Hanging brass lamp
        pole((.44,2.45,-.21),(.44,3.56,-.21),.011,82)
        m.shape(V(.44,2.32,-.21),[.265,.256,.084,.038],[0,.053,.176,.19],84,0,n=24)
        ball((.44,2.314,-.21),.086,114)
    elif sec<28:
        place(m,building('complete'))
        garden(m)
    if 36<=t<47.65:
        wall=t>=42
        roof=t>=45
        lean=0;dip=0;bank=0;nod=.21;turn=.24
        if t<39:
            box(-.6,.16,-2.56,4.29,.32,2.41,111)
            for j in range(-4,5):
                if j:box(-.6+.47*j,.16,-1.19,.465,.32,.32,111)
                for row in range(2):
                    if j:box(-.6+.47*j,.155+.15*row,-1.024,.46,.006,.01,82)
            for j in range(3):
                for k in range(2):box(-1.66+.48*k,.48+j*.324,-1.8,.46,.32,.32,111)
            u=ease(36.45,38.1,t);release=ease(38.22,38.9,t)
            o=V(-.6,.32,-1.67)
            p=V(-.6,1.013-.853*u,-1.32+.13*u)
            box(*p,.46,.32,.32,111)
            for d in [-1,1]:box(-.6+d*.107,p[1]+.161,p[2],.137,.003,.17,82)
            hands=[p+V(d*(.262+.132*release),.085+.39*release,-.021-.2*release) for d in [-1,1]]
            dip=-.38*u*(1-release);lean=.38*u*(1-release);turn=0;nod=.37
        else:
            place(m,building('complete' if roof else 'foundation'))
            if not roof:
                for x in [-2.49,-1.46,.15,1.29]:
                    for z in [-3.53,-1.26]:
                        if x==.15 and z==-1.26 and not wall:continue
                        lift=ease(39,39.65+.16*(x+2.49),t)
                        box(x,.32+1.44*lift,z,.15,max(.001,2.88*lift),.15,81)
                for y in [.51,1.29,2.93]:box(-.6,y,-3.53,4.15,.11,.14,81)
            if t<42:
                u=ease(39.18,41.31,t)
                theta=.97*(1-u)
                foot=V(.15,.32,-1.26)
                v=V(-sin(theta),cos(theta),0)
                box(*(foot+1.44*v),.175,2.88,.175,81,roll(theta))
                o=V(-.423,.32,-1.65)
                hands=[foot+v*(.93+.29*u)+V(0,0,-.103),foot+v*(.566+.267*u)+V(0,0,-.101)]
                dip=-.211*(1-u);bank=-.24*u;nod=.16-.39*u;turn=.06+.38*u
            else:
                if not roof:
                    for j in range(18):
                        x=-2.56+j*.23
                        if j==12:continue
                        box(x,1.76-2.91*(1-ease(42+.026*j,42.46+.026*j,t)),-1.115,.224,2.88,.071,105)
                    box(-.6,3.21,-1.24,4.21,.15,.18,81)
                    slide=1-ease(42,42.88,t)
                    box(.20+.23*slide,1.76,-1.115+.21*slide,.224,2.88,.071,105)
                    o=V(-.46,.023,-.759)
                    target=V(.20+.23*slide,1.13,-1.055+.21*slide)
                    hits=[43.32,43.91,44.56]
                else:
                    for x in [.04,1.67]:
                        for z in [-.246,.49]:pole((x,.02,z),(x,2.54,z),.052)
                    for d in [-1,1]:pole((.04,1.2+d*1.14,.48),(1.67,1.2-d*1.14,.48),.034)
                    box(.85,2.43,.128,1.89,.14,.89,81)
                    for j in range(3):box(.85,2.50,-.17+.29*j,1.91,.018,.275,112)
                    o=V(.49,2.51,.053)
                    target=V(1.16,3.44,-.277)
                    hits=[45.58,46.32,47.05]
                # Nail head and hammer share the same contact point on each strike.
                depth=.106-.032*sum(ease(h-.05,h,t) for h in hits)
                head=target+V(0,0,depth)
                pole(target,head,.012,82);ball(head,.027,82)
                swing=max(ease(h-.45,h-.17,t)*(1-ease(h-.17,h,t)) for h in hits)
                back=min(1,min(abs(t-h) for h in hits)*5)
                hand=head+V(-.19-.08*swing,-.226+.204*swing,.163+.13*back)
                steel=head+V(-.06*back,.049*back+.293*swing,.065+.238*back)
                pole(hand,steel,.03,113)
                box(*steel,.104,.108,.18,82,tilt(-.55*swing))
                box(*(steel+V(0,.003,-.091)),.098,.097,.034,111)
                hands=[o+V(-.34,.6,.09),hand] if roof else [target+V(-.125,-.32,.094),hand]
                bank=-.168+.105*swing;nod=.138-.11*swing
        m.still=0;m.shrug=0;m.headtilt=0
        first=len(m.v)
        h,H=pose(m,t,cast['B'],o,turn=turn,bank=bank,lean=lean,bob=dip,nod=nod,hands=[o+(p-o)/.648 for p in hands],expression='blink' if 41.72<t<41.84 else 'determined')
        for d in [-1,1]:m.ball(h+H@V(d*.078,-.124,.49),(.089,.025,.023),8,R=H@roll(-d*.19))
        for j in range(len(m.soles)-2,len(m.soles)):m.soles[j]=tuple(o+(q-o)*.648 for q in m.soles[j])
        for v in m.v[first:]:v[:,:3]=o+(v[:,:3]-o)*.648
    elif 78<=sec<102:place(m,building('complete'))
    elif sec<107 and not 49<=t<76 and s['house']!='empty':place(m,building(s['house']))
    if 49<=t<76 or sec>=107:pass
    elif 17.95<=sec<=23.25:
        mango(m,.94,-.35,False)
        v,f=build(True,.94,-.35)
        v=v.copy()
        off=8*4*13+5*57
        scale=max(.001,ease(17.95,19.35,sec)*(1-ease(22.25,23.25,sec)))
        pivot=V(.94,.51,-.35)
        v[off:,:3]=pivot+(v[off:,:3]-pivot)*scale
        place(m,(v,f[f.reshape(-1,3)[:,0].repeat(3)>=off]))
    elif t<29 or t>=32:mango(m,.94,-.35,93.16<=sec<102 or t<29 and (18<=sec<23 or sec<5))
    else:
        mango(m,.94,-.35,False)
        v,f=build(True,.94,-.35)
        v=v.copy()
        off=8*4*13+5*57
        p=V(.94,.51,-.35)
        q=min(1.,(t-29)/2.39)
        angle=1.327*q**2.33-.051*max(0,sin((t-31.39)*6.4))
        R=rot(.66)@roll(-angle)@rot(-.66)
        v[off:,:3]=(v[off:,:3]-p)@R.T+p
        v[off:,3:6]=v[off:,3:6]@R.T
        place(m,(v,f[f.reshape(-1,3)[:,0].repeat(3)>=off]))
    if 25<=t<32:
        retreat=ease(28.48,29.79,t)
        work=1-ease(28.46,28.92,t)
        stroke=sin(t*13)*work
        o=V(.003+.042*stroke-.64*retreat,.019,-.235+.36*retreat)
        grip=o+V(.445+.103*stroke-.19*retreat,.542+.113*retreat,-.057+.246*retreat)
        R=roll(-.61*retreat)
        def blade(x,y,w,h,c,ang=0):
            m.box(grip+R@V(x,y,-.025),(w,h,.038),c,R=R@roll(ang))
        blade(.462,0,.702,.094,98)
        for j in range(17):blade(.136+.039*j,-.047,.027,.027,98,pi/4)
        blade(.046,0,.221,.145,84)
        if work>.2:
            for j in range(16):
                u=(t*3+j*.197)%1
                ball((.74-u*(.21+.12*sin(j*32)),.49-.41*u*u,-.19+sin(j)*u*.14),(.018,.01,.01),112)
        m.still=0;m.shrug=0;m.headtilt=-.04*work
        first=len(m.v)
        feet=[]
        for side in [-1,1]:
            step=ease(28.48+(.5 if side==1 else 0),29.25+(.5 if side==1 else 0),t)
            foot=V(.003+.135*side-.64*step,.019+.093*sin(pi*step),-.235+.36*step)
            feet.append((o+(foot-o)/.648,0))
        h,H=pose(m,t,cast['B'],o,yaw=.21,turn=.42,nod=.32*work-.25*retreat+.27*ease(30.6,31.5,t),bank=-.18*work-.058*stroke+.11*retreat,lean=.11*work,bob=-.14*work,feet=feet,hands=[o+V(-.41,.79+.51*retreat,.22),o+(grip-o)/.648],expression='determined' if work>.6 else 'surprised')
        for d in [-1,1]:m.ball(h+H@V(d*.078,-.124,.49),(.089,.025,.023),8,R=H@roll(-d*.19))
        for j in range(len(m.soles)-2,len(m.soles)):m.soles[j]=tuple(o+(q-o)*.648 for q in m.soles[j])
        for v in m.v[first:]:v[:,:3]=o+(v[:,:3]-o)*.648
    if 18<=sec<23 or 49<=t<105 or 94<=sec<102:
        table_start=len(m.v)
        # Their regular coffee table
        for j in range(5):box(.94,.575,1.514+j*.128,1.29,.071,.123,81)
        for d in [-1,1]:
            for e in [-1,1]:box(.94+.517*d,.284,1.77+.218*e,.071,.564,.071,113)
        if t<76 and not 94<=sec<102 and not (61<=t<67):
            for d in [-1,1]:
                p=mug(t,d)
                m.shape(p,[.001,.098,.116,.118,.108],[0,.014,.168,.185,.19],98 if d==-1 else 105,0,n=22)
                ball(p+V(0,.18,0),(.11,.008,.11),87)
                for j in range(9):
                    def handle(n):return p+V(-d*(.097+.06*sin(n*pi/9)),.098+.055*cos(n*pi/9),0)
                    pole(handle(j),handle(j+1),.015,98 if d==-1 else 105)
        if 81<=sec<102:
            t=min(91.99,t) if sec<94 else 91.99
            for d in [-1,1]:
                x=.94+d*.297
                u=ease(82,86,t)
                y=.61
                p=V(x,y,1.83)
                if False:
                    start=76+(d+1)*.51
                    v=ease(start+.98,start+1.57,t)
                    end=p+V(d*(.208+.83*v),.046+.32*v,.004)
                    pole(end,end+V(d*.45,.21,-.26),.026,8)
                    ball(end,(.073,.084,.081),8)
                m.shape(p,[.006,.175,.217,.224,.21,.151,.005],[.002,.01,.042,.053,.054,.026,.025],98,0,n=26)
                w=.149*((1-u) if d>0 else 1-.32*u)
                if u>0:ball(p+V(0,.031,0),(.18*u*(1 if d>0 else .64),.012,.15*u),85)
                if w>.002:
                    box(x,y+.03+.5*w,1.83,w,w,w,86,rot(.2*d))
                    box(x-.024,y+.031+w,1.83,.023,.003,.79*w,88,rot(.2*d))
            if False:
                u=ease(80.5,81.25,t)
                p=V(.322-.75*u,1.102+.49*(1-ease(79,80.51,t))+.15*u,1.953)
                ball(p,(.086,.077,.076),8)
                pole(p,p+V(-.48,.19,-.18),.026,8)
            if t>=79:
                y=.612
                for d in [-1,1]:
                    for e in [-1,1]:pole((.57+.263*d,y,1.91+.19*e),(.57+.263*d,y+.425,1.91+.19*e),.014,81)
                for j in range(11):box(.57,y+.439,1.636+.056*j,.617,.036,.055,112)
        if 18<=sec<23:
            for verts in m.v[table_start:]:verts[:,1]-=.89*(1-ease(18,18.68,sec)*(1-ease(22.32,23,sec)))
    t=cue(sec)[-1]
    if A==47:
        p=ease(48.07,48.93,sec)
        X=.65+.58*p
        tip=V(X,1.091,1.69)
        pot=tip+V(.317,.049+.12*abs(2*p-1),0)
        ball(pot,(.194,.173,.167),82)
        pole(pot,tip,.036,82)
        ball(pot+V(0,.164,0),(.136,.029,.129),96)
        pole(pot+V(.148,0,0),pot+V(.281,.045,0),.04,81)
        grip=pot+V(.238,.041,0)
        ball(grip,.076,8);pole(grip,(1.72,.88,1.25),.028,8)
        if 47.19<sec<48.06 or 48.94<sec<49.86:pole(tip,(X,.78,1.69),.014,87)
    if 61<=t<67:
        for j in range(3):
            x=.82+j*.12
            box(x,.67,1.952,.085,.06,.089,96 if sec>=67+j else 111)
        if 66.45<sec<69.52:
            x=.82+.12*ease(67.15,67.85,sec)+.12*ease(68.15,68.85,sec)
            y=.75+.169*abs(sin(pi*sec))
            ball((x,y,2),.073,8);pole((x,y,2),(1.57,.864,1.36),.026,8)
        p=V(.94,1.084,1.77)
        ball((.94,.639,1.77),(.263,.041,.189),82);pole((.94,.63,1.77),p,.047,82)
        for j in range(4):
            q=pi*j/2+max(0,sec-67)*4+max(0,sec-68)*4+max(0,sec-69)*6
            ball(p+V(.167*cos(q),.167*sin(q),.032),(.177,.073,.033),105,roll(q))
        for j in range(32):
            def rim(i):return p+V(.359*cos(pi*i/16),.359*sin(pi*i/16),.095)
            pole(rim(j),rim(j+1),.018,82)
            if j%2==0:pole(p+V(0,0,.143),rim(j),.0065,82)
        ball(p+V(0,0,.134),.074,96)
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
            if 109+.27*j<=t<109.27+.27*j:
                hand=V(x,.458+h,z)
                ball(hand,.078,8)
                pole(hand,hand+V(.51,.3,-.17),.029,8)
        if t>110.15:
            for j in range(2):
                h=.21+.20*j+.63*(1-ease(110.15+.46*j,110.78+.46*j,t))
                if 110.15+.46*j<t<110.78+.46*j:
                    ball((1.24,h,.025),.079,8)
                    pole((1.24,h,.025),(1.86,h+.244,.074),.029,8)
                for d in [-1,1]:
                    box(.94,h,-.35+.34*d,.89,.063,.027,112)
                    box(.94+.398*d,h,-.35,.027,.063,.733,112)
    if t>=112:
        x=.94+2.22*(1-ease(112,114.14,t))
        for d in [-1,1]:
            ball((x+.48*d,.135,1.98),(.119,.119,.059),82)
            ball((x+.48*d,.135,2.034),(.043,.043,.022),111)
        box(x,.271,1.691,1.53,.092,.742,81)
        box(x,.681,1.691,1.349,.746,.625,98)
        for j in range(8):box(x-.129,.672+.076*(j-3.5),2.007,.951,.041,.021,82)
        box(x+.499,.671,2.011,.196,.576,.029,111)
        for j in range(2):ball((x+.501,.552+.209*j,2.028),.055,82)
    a,b,who=t-sec+A,t-sec+B,W
    level=(.15+.72*abs(sin(t*12.8)*cos(t*5.6)))*ease(a,a+.12,t)*(1-ease(b-.49,b-.19,t))
    m.uniforms.update(glint=level*{'B':-1,'R':1}.get(who,0),burst=(.12,.32,.06))
    if 8.45<=sec<9 or A!=47 and key not in ['saw','fall','build','wall','posts','roof','shoot','guard','stump']:
        for k in 'RB':perform(m,t,k,W,act,a,b,sec)
def perform(m,t,k,talk,act,a,b,sec):
    def leaf(p,r,c=83):m.ball(V(*p),r,c,n=10,m=7)
    o=anchor(t,k)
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
    if 49<=t<54:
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
    walking=105<=t<107
    feet=None
    if walking:
        feet=[]
        for e in (-1,1):
            q=pi*(t-105)*3
            walk=sin(pi*(t-105)/2)
            feet.append((o+V(.18*e,.103*walk*max(0,e*sin(q)),.217*e*walk*cos(q)),0))
    if 49<=t<54:
        feet=[(o+V(e*.168,.118*stride*max(0,e*sin(q)),e*.306*stride*cos(q)),0) for e in [-1,1]]
    seated=ease(53.41,54.86,sec) if 50<=sec<78 or 102<=sec<107 or sec>=111 else 0
    if seated:
        feet=[(o+V(e*.198,0,.43*seated),0) for e in [-1,1]]
    h,H=pose(m,t,cast[k],o,bob=-.173*seated,yaw=.068*d,turn=d*(.202+.062*glance+.034*sin(2*t)),lean=.035*point+.082*max(0,glance),feet=feet,nod=.265*glance+.055*sin(6*t+d)*(.92 if speaking else .22),bank=-d*(.077*point+.048*shrug+.014*sin(2*t+d)-.052*hot-.046*reaction),hands=hands,expression='blink' if blink else ('surprised' if k=='B' and (hot>.1 or reaction>.3) or t>=118 and k=='R' else 'determined' if k=='R' and act in ('ask','doubt') else 'neutral' if k=='B' and act not in ('proud','freeze') else 'smile'))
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
        xyz=v[:,:3];xyz-=.67*((xyz-h)@axis)[:,None]*axis*ease(.01,.93,float(xyz[:,1].mean()))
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
    frame=r.draw(round(t*60),still=True)
    frame=cv.LUT(frame,np.minimum(np.arange(256)*1.105+2,255).astype("uint8"))
    line=next(line for a,line in reversed(subs) if a<=t)
    x,y,p=caption(line)
    region=frame[y:y+p.shape[0],x:x+p.shape[1]]
    region[:]=region*(1-p[:,:,3:]/255.)+p[:,:,2::-1]
    region=frame[67:94,274:304]
    region[:]=region*(1-alpha)+mark[:,:,:3]*alpha
    return frame
