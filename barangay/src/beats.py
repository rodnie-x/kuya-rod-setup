"""Frozen animation tracks. These pose indices are not story continuity."""
import bisect,json
from pathlib import Path
data=json.loads(Path("acting.json").read_text())
beats=data["beats"]
rows=[(b[0],end,dict(cast=data["cast"],house=house)) for b,end,house in
      zip(beats,[b[0] for b in beats[1:]]+[120],data["house"])]
