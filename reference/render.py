import subprocess,os,sys,time
from pathlib import Path
from math import ceil
locations=[(0,'kitchen'),(56.8525,'kitchen'),(97.808,'cafe'),(135.4623,'lab'),(182.5595,'ice'),(230.4538,'yard'),(274.92,'lab'),(282.87,'kitchen'),(300,None)]
if os.path.exists("plan.json"):locations=__import__("json").load(open("plan.json"))["locations"]
def parts():
 for (a,env),(b,_) in zip(locations,locations[1:]):
  for i in range(ceil(a*60),ceil(b*60),600):
   yield i,min(i+600,ceil(b*60)),env
if __name__=='__main__':
 if len(sys.argv)>1:
  from film import draw
  a,b=map(int,sys.argv[1:])
  cmd='ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 60 -i - -c:v libx264 -threads 4 -preset veryfast -crf 17 -maxrate 9M -bufsize 14M -pix_fmt yuv420p -g 120 -vf scale=out_color_matrix=bt709 -colorspace bt709 -color_primaries bt709 -color_trc bt709 partial.mp4'
  with subprocess.Popen(cmd.split(),stdin=subprocess.PIPE) as p:
   for i in range(a,b):p.stdin.write(draw(i/60).tobytes())
   p.stdin.close()
   assert p.wait()==0
 else:
  start=time.time();names=[]
  for a,b,env in parts():
   name=f'frames-{a:05}.mp4'
   names.append("file '"+name+"'\n")
   if Path(name).exists():continue
   subprocess.run([sys.executable,'render.py',str(a),str(b)],env=dict(os.environ,SET=env),check=True)
   Path('partial.mp4').rename(name)
   print(b,env,round(time.time()-start),flush=True)
  Path('concat.txt').write_text(''.join(names))
  subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','concat.txt','-i','mix.m4a','-map','0:v','-map','1:a','-c','copy','-metadata','title=Kuya Rod','-metadata','artist=Kuya Rod','-metadata:s:a:0','language=fil','-movflags','+faststart','Kuya-Rod-Final-1080p60.mp4'],check=True)
