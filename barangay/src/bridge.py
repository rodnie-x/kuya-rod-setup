import sys
out=sys.stdout.buffer
sys.stdout=sys.stderr
import json,bisect
import runneighbor as env
from runneighbor import V,roll,np,pose,ease,sin,cos,pi,cv
from safe_captions import layout
p=json.load(open('plan.json'))
from plan import validate
from engine.core import rot, tilt
from dataclasses import replace

classic = validate(p).get('style') == 'classic_3d'
if classic:
    env.cast['R'] = replace(env.cast['R'], ratio=1.055)
    env.scene.cast = tuple(env.cast.values())
rows=p['shots']
times=[r[0] for r in rows]+[p['seconds']]
for row in rows:
    for line in row[-1].split('|'):
        if not layout(line):raise ValueError('Caption too wide: '+line)
cams=dict(wide=(-.48,.76,7.65,5.85,-8,12),pair=(0,.84,8,5.03,0,7),
 rod=(-.62,1.1,8,2.32,9,6),bert=(.62,1.12,8,2.3,-9,5),
 wheel=(-1.28,.49,7.1,2.84,-18,15),drive=(-1.24,.4,7.57,1.46,-10,12),
 lamp=(-.21,.54,8.13,2.4,3,18),feet=(-.2,.17,8.02,1.78,6,29),coffee=(0,.76,8.21,2.18,0,17))
def index(t):return max(0,bisect.bisect_right(times[:-1],t)-1)
def camera(t):
    i=index(t)
    a=np.array(cams[rows[i][2]])
    b=np.array(cams[rows[max(i-1,0)][2]])
    u=ease(times[i],times[i]+.78,t)
    x,y,z,h,az,el=b*(1-u)+a*u
    if rows[i][2] in ('wide','pair','rod','bert'):
        h*=1+.038*cos(1.04*t)*u
    az,el=np.deg2rad([az,el])
    v=V(sin(az)*cos(el),sin(el),cos(az)*cos(el))
    dist=h*.5/np.tan(np.deg2rad(17))
    return np.r_[V(x,y,z)+dist*v,-v,dist,34,0]
def when(act):return next((r[0] for r in rows if r[3]==act),500)
fit,test,fix,light,aim,find,pour,offer,sip=map(when,'fit test fix light aim find pour offer sip'.split())
def animate(m,t):
    i=index(t)
    a,who,cam,act,_=rows[i]
    u=ease(a,a+.66,t)*(1-ease(times[i+1]-.46,times[i+1],t))
    clock=t-max(0,min(t,test)-fit)-max(0,min(t,light)-fix)
    env.animate(m,116,clock)
    m.uniforms.update(glint=.52*abs(sin(14*t)),tm=t)
    if t>=fit:
        g=ease(fit,fit+2,t)
        C=V(-1.01-.098*ease(fix,fix+2,t),.36+.42*(1-g),7.64)
        m.box(C,(.24,.22,.19),82)
        for center,r,ang in [(V(-1.36,.36,7.67),.157,-.84*clock),(C+V(0,0,.11),.094,1.4*max(0,t-light))]:
            m.ball(center,(r,r,.045),113)
            m.box(center+V(0,0,.049),(1.74*r,.022,.012),98,R=roll(ang))
        L=V(-.22,.69,8.32)
        m.rod(V(-.48,.46,7.87),L,.031,82)
        m.ball(L,(.12,.104,.11),82)
        m.ball(L+V(.05,-.071*ease(aim,aim+1,t),.07),.092,98 if t>=light else 94)
    if when('search')<=t:
        g=ease(find,find+1.35,t)
        P=V(-.14-.30*g,.142-.09*g+.25*sin(pi*g),7.88+.39*g)
        m.ball(P,(.096,.033,.182),102)
        for side in (-1,1):m.rod(P+V(side*.084,.024,0),P+V(0,.074,.083),.018,98)
    for k,d in [('R',1),('B',-1)]:
        o=V(-d*.625,.034,8.14)
        talking=who==k
        shrug=(act in ('ask','shrug') and talking)*u
        point=(act=='point' and talking)*u
        reach=(k=='R' and act in ('search','fit','fix','aim','find'))*u
        scale=(.52 if k=='R' else .495) if classic else (.678 if k=='R' else .648)
        rest=1.42 if classic else .66
        hands=[o+V(e*.464,rest+.46*shrug,.18+.024*sin(t*3)) for e in [-1,1]]
        j=int(d==1)
        hands[j]+=V(.29*d,.59,.02)*point
        hands[0]+=V(-.26,-.21,-.4)*reach
        if k=='R' and act in ('search','find'):
            m.rod(o+(hands[1]-o)*scale,V(-.13+.07*sin(4*t),.18,7.89),.016,81)
        if t>=pour:
            q=ease(offer,offer+1,t)
            s=ease(sip+1,sip+2,t)
            cup=V(.25-.5*q-.34*s,.79+.18*q+.13*s,8.56)
            if k=='B':
                bottle=V(.34,1.09,8.54)
                m.ball(bottle,(.089,.22,.089),82,R=roll(.72*u))
                hands[0]=o+(bottle-o)/scale
                if act=='pour' and u>.4:m.rod(bottle+V(-.08,-.14,0),cup,.012,87)
            if (k=='B')==(q<.5):hands[j]=o+(cup-o)/scale
            if k=='R':
                m.ball(cup,(.079,.047,.079),96)
                m.ball(cup+V(0,.041,0),(.067,.008,.067),87)
        first=len(m.v)
        m.still=0
        m.headtilt=.03*sin(t*2+d)
        m.shrug=shrug
        h,H=pose(m,t,env.cast[k],o,yaw=.08*d,turn=.24*d-.38*reach,lean=.19*reach,
            nod=.24*reach+(.07 if talking else .014)*sin(t*6),hands=hands,
            expression='blink' if (t+d)%3.7<.12 else 'surprised' if shrug>.4 else 'determined' if k=='R' else 'smile')
        if k=='B':
            for e in [-1,1]:m.ball(h+H@V(e*.078,-.124,.49),(.089,.025,.023),8,R=H@roll(-e*.19))
        elif classic:
            # Anchor the beads to the torso using the stock hip-to-head offset.
            body=rot(.08*d) @ tilt(.19*reach)
            for j in range(-5,6):
                m.ball(h+body@V(.047*j,-.57+.0046*j*j,.256-.004*j*j),.031,31)
        else:
            for j in range(-5,6):m.ball(m.chest(.047*j,.92+.0046*j*j,.338-.004*j*j),.031,31)
        axis=m.eye-h
        axis/=np.linalg.norm(axis)
        for j in range(len(m.soles)-2,len(m.soles)):
            m.soles[j]=tuple(o+(v-o)*scale for v in m.soles[j])
        for v in m.v[first:]:
            xyz=v[:,:3]
            if not classic:
                xyz-=.67*((xyz-h)@axis)[:,None]*axis*ease(.01,.93,float(xyz[:,1].mean()))
            xyz[:]=o+(xyz-o)*scale
env.shot.spline=camera
env.shot.shadow=((0,1,7),9)
env.scene.animate=animate
def draw(t):
    i=index(t)
    line=rows[i][-1].split('|')
    j=int(len(line)*(t-times[i])/(times[i+1]-times[i]))
    env.subs=[(0,line[j])]
    frame=env.draw(t)
    frame=cv.LUT(frame,np.clip(np.arange(256)[:,None]*np.array([[.99,.88,.85]]),0,255).astype("uint8").reshape(256,1,3))
    if t>=light:
        if rows[i][2]=="lamp" and t-times[i]>.8:
            y,x=np.ogrid[:568,:320]
            glow=np.exp(-((x-158)**2+(y-261)**2)/3000)
            frame=cv.add(frame,(glow[:,:,None]*np.array([5,45,83])).astype("uint8"))
    return frame
if __name__=='__main__':
    for i in range(int(sys.argv[1]),int(sys.argv[2])):out.write(draw(i/20).tobytes())
