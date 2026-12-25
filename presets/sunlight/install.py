"""Install the sunlight renderer only inside a fresh work folder."""
from pathlib import Path
import shutil
import subprocess

here = Path(__file__).resolve().parent
root = here.parents[1]


def install(folder):
    shutil.copytree(root / "engine", folder / "engine", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy(here.parent / "farm/valley.png", folder)
    for source in (here / "overlay").glob("*.py"):
        shutil.copy(source, folder)
    subprocess.run(["patch", "--batch", "--fuzz=0", "-p1", "-i", here / "engine.patch"],
                   cwd=folder, check=True)
