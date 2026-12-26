from engine.core import V,roll
from math import atan,cos,sin
import numpy as np
def house(m,x,y,z,stage):
    if stage=='empty':return
    def block(dx,h,d,w,H,D,k,R=np.eye(3)):m.box(V(x+dx,y+h,z+d),(w,H,D),k,R=R)
    block(0,.16,0,4.29,.32,2.73,111)
    if stage=='foundation':return
    # 2.12 m doorway, above a 32 cm plinth. Roof ridge is 4.56 m high.
    block(0,1.76,0,4.16,2.92,2.5,105)
    for i in range(18):block(-2.04+i*.24,1.79,1.26,.029,2.88,.033,105)
    if stage=="walls":return
    for i in range(26):
        w=4.16*(1-i/26)
        block(0,3.22+.05*i,.005,w,.06,2.51,112)
    for i in range(5):
        block(0,3.45+.091*i,1.28,.74-.068*i,.063,.055,87)
        block(0,3.475+.091*i,1.34,.77-.068*i,.026,.11,81)
    door=.74
    block(door,1.39,1.31,1.12,2.24,.115,31)
    block(door,1.38,1.387,.94,2.12,.06,113)
    for a in (-1,1):
        for b in (.85,1.88):
            block(door+a*.214,b,1.423,.372,.874,.038,81)
            block(door+a*.214,b,1.45,.318,.82,.04,113)
    m.ball(V(x+door+.324,1.28,z+1.52),.048,115)
    for j in range(3):block(door,.26-.096*j,1.53+j*.24,1.31,.12,.32,111)
    block(-.934,1.832,1.312,1.45,1.34,.12,31)
    for i in range(3):
        for j in range(2):block(-1.382+.45*i,1.53+.605*j,1.39,.40,.56,.048,80)
    block(-.934,1.13,1.354,1.615,.112,.25,81)
    block(-.934,2.545,1.37,1.62,.09,.224,81)
    block(0,2.685,1.35,4.21,.078,.13,31)
    for j in range(18):block(-1.948+j*.229,2.867,1.292,.148,.112,.044,82)
    for dx in (-1.89,1.89):
        block(dx,1.597,1.48,.134,3.18,.155,81)
        for h in (.282,.422,2.787,2.94):block(dx,h,1.48,.193,.09,.218,31)
    # Low porch light, braces and an exposed wooden header.
    block(.74,2.972,1.574,.218,.196,.078,87)
    block(.74,2.979,1.635,.161,.134,.062,114)
    for d in (-1,1):
        block(d*1.691,2.765,1.485,.103,.688,.092,81,roll(d*.82))
    block(0,3.054,1.479,4.305,.148,.198,81)
    pitch=atan(.626)
    for d in (-1,1):
        R=roll(-pitch*d)
        block(1.222*d,3.803,.07,2.926,.096,3.846,84,R)
        for j in range(25):block(1.24*d,3.853,-1.791+j*.156,2.915,.047,.038,84,R)
        block(1.23*d,3.765,2.025,2.965,.14,.12,31,R)
        block(1.23*d,3.662,1.962,2.977,.073,.158,81,R)
    block(0,4.568,.076,.145,.104,3.91,84)
