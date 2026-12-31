import json, os, sys
raw = sys.stdin.buffer.read()
enc = "utf-8-sig" if raw.startswith(b"\xef\xbb\xbf") else "utf-8"
try:
    raw.decode(enc)
except UnicodeDecodeError:
    enc = "latin-1"
tmp = "encoding.json.tmp"
with open(tmp, "w", encoding="utf-8") as f:
    json.dump({"encoding": enc, "bytes": len(raw)}, f, separators=(",", ":"))
os.replace(tmp, "encoding.json")