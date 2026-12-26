import gzip, io, os, tarfile
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
def lock(b, key): iv = os.urandom(12); return iv + AESGCM(bytes.fromhex(key)).encrypt(iv, b, None)
def unlock(b, key): return AESGCM(bytes.fromhex(key)).decrypt(b[:12], b[12:], None)
def pack(files):
    o = io.BytesIO()
    with tarfile.open(fileobj=o, mode="w:gz", compresslevel=9) as t:
        for f in files: t.add(f, Path(f).name)
    return o.getvalue()
def unpack(b, to):
    Path(to).mkdir(parents=True, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(b)) as t: t.extractall(to, filter="data")
