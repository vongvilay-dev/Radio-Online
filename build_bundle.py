import re
import zipfile
from pathlib import Path

PLAYLIST = Path("working-channels-with-logos.m3u8")
ZIP_OUT = Path("working-channels-logos.zip")
LOGO_RE = re.compile(r'tvg-logo="([^"]+)"')

text = PLAYLIST.read_text(encoding="utf-8")
logos = sorted(set(LOGO_RE.findall(text)))

missing = []
for rel in logos:
    # ປັບ path ທີ່ຂຶ້ນຕົ້ນດ້ວຍ ./ ໃຫ້ກົງກັບໂຄງສ້າງພາຍໃນ ZIP
    clean = rel[2:] if rel.startswith("./") else rel
    if not Path(clean).is_file():
        missing.append(rel)

if missing:
    raise SystemExit("ບໍ່ພົບໄຟລ໌ໂລໂກ້:\n" + "\n".join(missing))

with zipfile.ZipFile(ZIP_OUT, "w", compression=zipfile.ZIP_DEFLATED) as zf:
    zf.write(PLAYLIST, arcname=PLAYLIST.name)
    for rel in logos:
        clean = rel[2:] if rel.startswith("./") else rel
        zf.write(clean, arcname=clean)

print(f"ສ້າງ {ZIP_OUT} ສຳເລັດແລ້ວ: 1 playlist ແລະ {len(logos)} logos.")
