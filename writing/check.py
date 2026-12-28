"""Check a local Kuya Rod Markdown draft without printing its contents."""
import re
import sys
from pathlib import Path

def check(text):
    errors = []
    scenes = []
    for line in text.splitlines():
        if line.startswith("## "):
            m = re.fullmatch(r"## (\d+):([0-5]\d)[–-](\d+):([0-5]\d) \| (.+)", line.strip())
            if not m:
                errors.append("Use ## M:SS–M:SS | re-hook for each scene")
                continue
            a,b,c,d = map(int, m.groups()[:4])
            start, end = a*60+b, c*60+d
            if start != (scenes[-1][1] if scenes else 0):
                errors.append(f"Scene {len(scenes)+1} has a gap or overlap")
            if not 8 <= end-start <= 12:
                errors.append(f"Scene {len(scenes)+1} needs 8–12 seconds")
            scenes.append((start,end,[]))
        elif scenes and line.strip() and not line.startswith("#"):
            speaker, sep, words = line.partition(":")
            if not (sep and speaker.strip() and words.strip()):
                errors.append(f"Scene {len(scenes)} needs Speaker: dialogue")
            scenes[-1][2].append(words.strip())
    if not scenes or not 90 <= scenes[-1][1] <= 120:
        errors.append("Expected 90–120 seconds")
    if any(not lines for _,_,lines in scenes):
        errors.append("Empty scene")
    if not scenes or not scenes[-1][2] or not scenes[-1][2][-1].endswith("?"):
        errors.append("End on a viewer question")
    return errors

if __name__ == "__main__":
    issues = check(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print("\n".join(issues) or "Structure passed. Review pacing, voice, continuity and sources separately.")
    sys.exit(bool(issues))
