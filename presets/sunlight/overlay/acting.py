from engine.core import ease
from math import sin,pi
def acting(m,t):
 def beat(a,b,c,d):return ease(a,b,t)-ease(c,d,t)
 ask=beat(0,.53,.88,1.5)
 look=beat(.94,1.64,2.4,3.05)
 doubt=beat(3,3.64,4.95,5.44)
 stop=beat(5.15,5.52,6.23,6.72)
 explain=beat(6.39,7.18,10.06,10.93)
 aside=beat(10.68,11.35,12.16,12.88)
 rise=beat(11.95,12.69,12.91,13.27)
 shrug=beat(13.35,13.88,14.23,14.79)
 hold=beat(13.36,14.12,15.2,16)
 m.shrug=shrug
 m.headtilt=.105*ask-.17*doubt+.08*aside-.105*hold
 m.still=stop
 lean=.15*ask+.11*look-.06*doubt+.09*stop+.095*explain+.095*aside-.04*rise+.11*hold
 bank=.052*ask-.058*look-.065*doubt-.048*explain+.057*aside-.025*hold
 x=-.174+.045*look-.065*doubt+.06*explain-.03*aside
 b=-.033*ask-.036*look+.034*doubt-.025*stop+.063*rise+.046*shrug
 yaw=.42*look+.39*explain-.14*doubt+.12*aside+.135*sin((t-5.45)*2*pi/.74)*beat(5.42,5.63,5.99,6.21)
 nod=.055*ask+.44*look-.075*doubt+.115*beat(5.5,5.77,5.84,6.05)+.43*explain+.06*aside-.1*rise+.062*hold
 return x,b,yaw,nod,bank,lean
