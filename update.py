"""Update the 3D release metadata without downloading all the font variants."""

import base64
import json
import re
from pathlib import Path
from urllib.request import urlopen

with urlopen(
    "https://api.github.com/repos/googlefonts/noto-emoji/releases/latest", timeout=30
) as response:
    release = json.load(response)

tag = release["tag_name"]
if not re.fullmatch(r"[A-Za-z0-9_.-]+", tag):
    raise ValueError("Unexpected release tag")
match = re.search(r"^3D\s*-\s*v([0-9]+\.[0-9]+)\s*$", release["body"], re.MULTILINE)
if not match:
    raise ValueError("Missing 3D version in release notes")

url = f"https://raw.githubusercontent.com/googlefonts/noto-emoji/{tag}/3D/fonts/Noto-3D-192.ttf"
with urlopen(url, timeout=30) as response:
    pointer = response.read(1024).decode("ascii")
oid = re.search(r"^oid sha256:([0-9a-f]{64})$", pointer, re.MULTILINE)
if not oid:
    raise ValueError("Missing SHA-256 in Git LFS pointer")
digest = base64.b64encode(bytes.fromhex(oid[1])).decode("ascii")
source = {"tag": tag, "version": match[1], "hash": f"sha256-{digest}"}
path = Path("source.json")
current = json.loads(path.read_text())
if tag == current["tag"] and source != current:
    raise ValueError("Published release changed in place")
if source != current:
    path.write_text(json.dumps(source, indent=2) + "\n")
print(f"Noto Color Emoji 3D {match[1]} ({tag})")
