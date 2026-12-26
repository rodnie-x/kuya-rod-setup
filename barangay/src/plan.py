"""Shared data-only boundary for the gateway and renderer."""
from typing import Literal, get_args

Style = Literal["sunlight_25d", "classic_3d"]
STYLES = get_args(Style)
DEFAULT = STYLES[0]

def check_style(style):
    if style not in STYLES:
        raise ValueError("Unsupported style. Choose " + " or ".join(STYLES))
    return style

def validate(p):
    if type(p)!=dict or set(p)-{'style'}!={'seconds','shots'}:
        raise ValueError('Expected seconds and shots')
    check_style(p.get('style', DEFAULT))
    d=p['seconds']
    if type(d)!=int or not (d==6 or 90<=d<=120):
        raise ValueError('Use 6 or 90–120 seconds')
    rows=p['shots']
    if not isinstance(rows,list) or not 1<=len(rows)<=60:
        raise ValueError('Use 1–60 shots')
    prev=-1
    for row in rows:
        if type(row)!=list or len(row)!=5:
            raise ValueError('Expected five fields')
        t,w,cam,act,line=row
        if type(t)!=int or not prev<t<d or (prev==-1 and t!=0):
            raise ValueError('Start at zero and increase whole seconds')
        if w not in ['R','B','N'] or cam not in ['wide','pair','rod','bert','wheel','lamp','feet','drive','coffee']:
            raise ValueError('Unknown speaker or camera')
        if act not in ['ask','point','idle','shrug','search','fit','test','fix','light','aim','find','pour','offer','sip']:
            raise ValueError('Unknown action')
        if type(line)!=str or not line.isprintable() or len(line)>180 or any(not c.strip() or len(c)>32 for c in line.split('|')):
            raise ValueError('Split captions with |')
        prev=t
    return p
