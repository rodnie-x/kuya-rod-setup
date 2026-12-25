import os,sys,subprocess as sp
from pathlib import Path
from render import locations
if len(sys.argv)==4:
    from film import draw
    import cv2
    start,end,step=map(int,sys.argv[1:])
    with os.fdopen(int(os.environ['VIDEO_FD']),'wb') as out:
        for i in range(start,end,step):
            out.write(cv2.resize(draw(i/60),(540,960),interpolation=cv2.INTER_AREA).tobytes())
else:
    duration=int(sys.argv[1])
    import math
    with sp.Popen('ffmpeg -loglevel error -y -f rawvideo -s 540x960 -pix_fmt bgr24 -r 20 -i - -i mix.m4a -map 0:v -map 1:a -c:v libx264 -pix_fmt yuv420p -preset veryfast -c:a copy -shortest -movflags +faststart preview.mp4'.split(),stdin=sp.PIPE) as p:
        for (a,env),(b,_) in zip(locations,locations[1:]):
            first=math.ceil(a*20)*3
            last=math.ceil(min(duration,b)*20)*3
            if first>=last:break
            sp.run([sys.executable,'preview.py',str(first),str(last),'3'],env=dict(os.environ,KR_DRAFT='1',SET=env,VIDEO_FD=str(p.stdin.fileno())),pass_fds=(p.stdin.fileno(),),check=True)
        p.stdin.close()
        if p.wait():raise SystemExit('Preview encode failed')
