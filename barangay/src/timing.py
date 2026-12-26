from safe_captions import layout
import bisect,json
parts=[]
for line in open('script.txt'):
    a,t,w,txt=line.strip().split(' ',3)
    parts.append((float(a),float(t),w,txt))
ends=[p[0] for p in parts[1:]]+[120]
starts2=[p[0] for p in parts]
subs=[]
for (a,t,w,txt),b in zip(parts,ends):
    words=txt.split('|')
    for j,x in enumerate(words):
        if not layout(x):print('LONG',x)
        subs.append([round((a+(b-a)*j/len(words))*20)/20,x])
def cue(sec):
    i=bisect.bisect_right(starts2,sec)-1
    a,start,w,_=parts[i]
    end={9:2.9,11.5:10.9,18:18,20:22,23:9,25:25,41:48.99,47:54.3,112.5:14,57.5:57.99,59:60,60.5:60.99,73:74,81:78,85:82,88:86,90:89,92:92,94:18,96:97,99.5:18,105:74,109:112,115.5:11,118.6:10.99}.get(a,start+ends[i]-a)
    return a,ends[i],w,start+(end-start)*(sec-a)/(ends[i]-a)
if __name__=='__main__':json.dump(subs,open('fable-cues.json','w'),ensure_ascii=False)
