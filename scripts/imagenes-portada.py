#!/usr/bin/python3
"""Imágenes de las 13 portadas a partir de las capturas en bruto del iPhone de 6,3" de la app
(AppStoreScreenshotsUITests: <bruto>/<idioma>/iphone-6.3/<nombre>.png, 1206 × 2622).

Uso: /usr/bin/python3 scripts/imagenes-portada.py <bruto> [--solo=<nombre>,<nombre>…] [<idioma>…]
Con --solo, solo esas imágenes (las demás de img/ no se tocan).
Deja img/<nombre>.jpg (español) e img/<carpeta>/<nombre>.jpg (pt-PT va en img/pt/), a 660 px de ancho,
JPEG de calidad 85. Un idioma al que le falte alguna captura se salta y se dice cuál falta."""
import sys
from pathlib import Path

from PIL import Image

NOMBRES = ["01-sesion", "02-mapa", "03-resumen", "04a-perfil", "05-salud", "06-hoy", "07-temporada",
           "08-temporada-records", "09-comparador", "10-comparador-rendimiento", "12-comparador-mapa",
           "13-replay", "15-actividad-en-vivo", "20-grupo-mapa", "21-grupo-podio"]
IDIOMAS = ["es", "en", "fr", "de", "it", "ja", "nl", "pl", "pt-PT", "ru", "sv", "cs", "da"]
ANCHO = 660
RAIZ = Path(__file__).resolve().parent.parent


def destino(idioma):
    if idioma == "es":
        return RAIZ / "img"
    return RAIZ / "img" / ("pt" if idioma == "pt-PT" else idioma)


def main():
    bruto = Path(sys.argv[1])
    resto = sys.argv[2:]
    nombres = NOMBRES
    if resto and resto[0].startswith("--solo="):
        nombres = resto.pop(0).removeprefix("--solo=").split(",")
        assert all(n in NOMBRES for n in nombres), nombres
    for idioma in resto or IDIOMAS:
        origen = bruto / idioma / "iphone-6.3"
        faltan = [n for n in nombres if not (origen / f"{n}.png").exists()]
        if faltan:
            print(idioma, "SE SALTA, faltan:", " ".join(faltan))
            continue
        d = destino(idioma)
        d.mkdir(parents=True, exist_ok=True)
        for n in nombres:
            im = Image.open(origen / f"{n}.png").convert("RGB")
            alto = im.height * ANCHO // im.width
            im.resize((ANCHO, alto), Image.LANCZOS).save(d / f"{n}.jpg", quality=85, optimize=True)
        print(idioma, len(nombres), "imágenes en", d.relative_to(RAIZ))


if __name__ == "__main__":
    main()
