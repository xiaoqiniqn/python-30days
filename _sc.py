import shutil, subprocess, sys
from pathlib import Path
ROOT = Path(".").resolve()
tmp = ROOT / ".selfcheck"
if tmp.exists(): shutil.rmtree(tmp)
tmp.mkdir()
bad = []
days = ["day_001", "day_002", "day_003"]
for name in days:
    src = ROOT / "content" / name
    work = tmp / name; work.mkdir()
    shutil.copyfile(src / "test_exercise.py", work / "test_exercise.py")
    shutil.copyfile(src / "solution.py", work / "exercise.py")
    p = subprocess.run([sys.executable, "-m", "unittest", "test_exercise"], cwd=work, capture_output=True, text=True)
    print(("OK   " if p.returncode == 0 else "FAIL ") + name)
    if p.returncode: bad.append(name); print((p.stdout or "") + (p.stderr or ""))
shutil.rmtree(tmp, ignore_errors=True)
print(f"{len(days)-len(bad)}/{len(days)}", bad)
