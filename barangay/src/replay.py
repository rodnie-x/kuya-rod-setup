"""Map the approved edit to its original scene clocks, then stream raw frames."""
from timing import parts
import json
import importlib
import sys
import numpy as np
from pathlib import Path

cuts = json.loads(Path('cuts.json').read_text())
clock = [p[0] for p in parts] + [120]
assert len(cuts) == len(clock)
# Half-open ranges in local animation seconds. These are NOT audio timecodes.
stages = [(0,'runlot'),(27,'rungaragebuild'),
          (47,'indoor'),(50,'gindoor'),(55,'indoor'),(74,'exiting'),
          (75,'rungexiting'),(82,'exiting'),(91,'walk'),(93,'runoldlot'),
          (107,'runneighbor')]

def frame(i):
    if 1725 <= i < 1860:
        return ('runshortdusk' if i < 1790 else 'runshortneighbor'), i/20
    # Removed the superseded 'Tapos na ang bahay' and window lines.
    at = i/20 + (3.11 if 676 <= i < 1725 else 0)
    t = int(np.interp(at,cuts,clock)*20+1e-5)/20
    return next(name for start,name in reversed(stages) if t>=start), t

if __name__=='__main__':
    import itertools, subprocess
    first,last=map(int,sys.argv[1:3])
    if len(sys.argv)==3:
        # Isolate each OpenGL context. Only the child writes to the raw pipe.
        for name,group in itertools.groupby(range(first,last),lambda i:frame(i)[0]):
            frames=list(group)
            print(name,frames[0],file=sys.stderr,flush=True)
            subprocess.run([sys.executable,__file__,str(frames[0]),str(frames[-1]+1),name],check=True)
    else:
        stream=sys.stdout.buffer
        sys.stdout=sys.stderr
        scene=importlib.import_module(sys.argv[3])
        for i in range(first,last):
            image=scene.draw(frame(i)[1])
            assert image.shape==(568,320,3) and image.dtype==np.uint8
            stream.write(image.tobytes())
