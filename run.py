import gzip, os, subprocess, sys, tempfile
from pathlib import Path
from box import lock, pack, unlock, unpack
key = os.environ.get("KEY", "").strip()
if len(key) != 64: sys.exit("The secret KEY is missing or incomplete.")
T = Path(tempfile.mkdtemp()); unpack(unlock(Path("program.bin").read_bytes(), key), T / "p")
if Path("state.bin").exists(): unpack(unlock(Path("state.bin").read_bytes(), key), T / "s")
(T / "s").mkdir(exist_ok=True)
if subprocess.run([sys.executable, T / "p/job.py", T / "s", T / "d.json"]).returncode: sys.exit(1)
out = Path("out"); out.mkdir(exist_ok=True)
(out / "data.bin").write_bytes(lock(gzip.compress((T / "d.json").read_bytes(), 9, mtime=0), (T / "p/web.txt").read_text().strip()))
(out / "state.bin").write_bytes(lock(pack(sorted((T / "s").iterdir())), key))
