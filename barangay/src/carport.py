from engine.core import V,roll,ease
from math import sin,cos
def rear(m,progress=1):
 for j in range(15):
    h=2.64*ease(.027*j,.54+.027*j,progress)
    if h>.001:m.box(V(1.71+.222*j,.04+h/2,-3.58),(.213,h,.077),113 if j%3 else 81)
def full(m):
 rear(m)
 for x in (1.76,4.77):
    for z in (-3.66,.62):m.box(V(x,1.43,z),(.14,2.86,.14),81)
 m.box(V(3.26,2.83,-1.52),(3.49,.16,4.86),84)
 m.box(V(3.26,2.7,.82),(3.5,.142,.15),112)
 for j in range(17):m.box(V(1.58+.21*j,2.936,-1.52),(.05,.06,4.86),84)
 m.box(V(3.26,.008,-1.52),(3.44,.065,4.9),111)
