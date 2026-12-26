import json,copy,bisect
from pathlib import Path
def read(p):return json.loads(Path(p).read_text())
def save(p,data):Path(p).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
def require(ok,msg):
    if not ok:raise ValueError(msg)
def plan(base,ep):
    d=ep['duration']
    require(isinstance(d,int) and 90<=d<=120,'duration outside 90–120')
    require(ep['episode']==base['episode']+1,'load latest approved snapshot')
    require(ep['season'] in (base['season'],base['season']+1),'season gap')
    require(ep['source'].startswith('https://') and ep['fact'],'provide fact and checked source')
    boundaries={shot[0] for shot in ep['shots']}
    require(all(type(t) is int for t in boundaries),'use whole seconds')
    states=[copy.deepcopy(base)]
    times=[0]
    mango_day=base['day']
    for t,day,key,old,new in ep['events']:
        s=copy.deepcopy(states[-1])
        require(t in boundaries and type(day) is int,'event must start a shot and use a whole story day')
        require(times[-1]<=t<d and day>=s['day'],'time moved backwards')
        require(key in ('house','mango','ac','region','relationships','garage','fence','furniture','generator','bridge_light','wheel') and key in s and s[key]==old,'continuity conflict: '+key)
        if key=='mango':require((old,new) in [('mature','stump'),('stump','sprout'),('sprout','mature')],'invalid growth')
        if key=='mango' and new!='stump':
            require(day>mango_day,'growth requires elapsed time')
        if key=='mango':mango_day=day
        if key=='garage':
            require((old,new) in [('absent','foundation'),('foundation','posts'),('posts','rear wall'),('rear wall','complete')],'invalid garage sequence')
        if key=='fence':
            require(type(new) is bool and (not new or s['mango']=='sprout'),'protect the sprout after it appears')
        if key=='furniture':
            require(new in ('living room','garage') and (new!='garage' or s['garage']=='complete'),'invalid furniture location')
        if key in ('generator','bridge_light','wheel'):
            require(type(new) is str and new.strip() and new!=old,'describe a change in the equipment')
        if key=='house':
            require(new in ('empty','foundation','walls','complete'),'unknown construction phase')
        if key=='ac':
            require(new in ('absent','delivered'),'unknown AC state')
        s[key]=new;s['day']=day
        states.append(s);times.append(t)
    shots=ep['shots']
    require(shots[0][0]==0,'missing opener')
    timeline=[]
    for i,(t,who,action,text,*flash) in enumerate(shots):
        end=shots[i+1][0] if i+1<len(shots) else d
        require(t<end and who in (*base['cast'],'wide','house','tree','stump','delivery','fan','floor') and text.strip(),'invalid shot')
        state=states[bisect.bisect_right(times,t)-1]
        if flash:
            choices=[s for s in states if s['day']<=flash[0]]
            require(choices and flash[0]<=states[-1]['day'],'unknown flashback')
            state=choices[-1]
        timeline.append([t,end,who,action,text,state])
    final=copy.deepcopy(states[-1])
    final.update(episode=ep['episode'],season=ep['season'])
    final['memories'].append(ep['memory'])
    return timeline,final

def latest(here):
    files=sorted((here/'history').glob('*.json'))
    return read(files[-1])['state'] if files else read(here/'start.json')
