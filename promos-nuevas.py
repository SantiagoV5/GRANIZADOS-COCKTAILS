from pathlib import Path
import shutil
from PIL import Image

carpeta = Path("src/fotos-nuevas")
base = Path("src/imports")
respaldo = Path.home() / "Desktop" / "promos-respaldo"
respaldo.mkdir(exist_ok=True)

for nombre in ("viernes", "martes"):
    fuentes = list(carpeta.glob(f"promo-{nombre}.*"))
    destinos = list(base.rglob(f"promo-{nombre}.webp"))
    if len(fuentes) != 1 or len(destinos) != 1:
        print(f"promo-{nombre}: fuentes={len(fuentes)}, destinos={len(destinos)}, revisar")
        continue
    destino = destinos[0]
    shutil.copy2(destino, respaldo / destino.name)
    img = Image.open(fuentes[0]).convert("RGB")
    img.thumbnail((900, 1200), Image.LANCZOS)
    img.save(destino, "WEBP", quality=80, method=6)
    print(f"{destino}: {destino.stat().st_size/1024:.0f} KB, {img.size}")
