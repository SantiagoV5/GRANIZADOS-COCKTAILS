from pathlib import Path
from PIL import Image

carpeta = Path("src/fotos-nuevas")
destino = Path("src/imports/web")
if not destino.exists():
    raise SystemExit("No existe src/imports/web")

pares = {"mangomaracuya-15k": "mangomaracuya-gomas", "mangomaracuya-20k": "mangomaracuya"}
for origen, nombre in pares.items():
    fuentes = list(carpeta.glob(f"{origen}.*"))
    if len(fuentes) != 1:
        print(f"{origen}: encontré {len(fuentes)}, revisar")
        continue
    if fuentes[0].suffix.lower() in (".jpg", ".jpeg"):
        print(f"AVISO: {fuentes[0].name} es JPG, no tiene transparencia")
    img = Image.open(fuentes[0]).convert("RGBA")
    img.thumbnail((600, 900), Image.LANCZOS)
    out = destino / f"{nombre}.webp"
    img.save(out, "WEBP", quality=80, method=6)
    print(f"{out}: {out.stat().st_size/1024:.0f} KB, {img.size}")
