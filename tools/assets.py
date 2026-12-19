"""Prepara las imagenes y las fuentes de la web a partir de raw/.

Uso: python tools/assets.py  (desde la carpeta del portfolio)
Las imagenes se guardan sin metadatos (sin EXIF ni ubicacion).
"""
from pathlib import Path
from PIL import Image
from fontTools.ttLib import TTFont
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / 'raw'
OUT = ROOT / 'docs'

# (carpeta, archivo de origen, nombre final, tipo) ; tipo 'foto' o 'pixel'
IMAGES = [
    ('duckguessr', 'hero.jpg', 'hero', 'foto'),
    ('duckguessr', 'guess.jpg', 'guess', 'foto'),
    ('duckguessr', 'wheel.jpg', 'wheel', 'foto'),
    ('duckguessr', 'upside-down.jpg', 'upside-down', 'foto'),
    ('duckguessr', 'victory.jpg', 'victory', 'foto'),
    ('duckpad', '01-controller.png', 'controller', 'foto'),
    ('duckpad', '02-editor.png', 'editor', 'foto'),
    ('duckpad', '04-home.png', 'home', 'foto'),
    ('duckpad', '03-controller-portrait.png', 'portrait', 'foto'),
    ('duckpad', 'icon-512.png', 'icon', 'icono'),
    ('ducktape', 'app.png', 'app', 'foto'),
    ('ducktape', 'icon.png', 'icon', 'icono'),
    # el Danigotchi terminado sobre la mesa, recortado alrededor de la carcasa
    ('tamagotchi', 'pato-foto.jpg', 'pato', 'foto'),
    ('tamagotchi', 'foto-montaje.jpg', 'montaje', 'foto'),
    # render del visor 3D montado y encendido (animacion-montaje/capturas/render-portada.png del repo del tamagotchi)
    ('tamagotchi', 'render-portada.png', 'render', 'recorte'),
    ('tamagotchi', 'casa.png', 'casa', 'pixel'),
    ('tamagotchi', 'ajedrez.png', 'ajedrez', 'pixel'),
    ('tamagotchi', 'corre.png', 'corre', 'pixel'),
    ('tamagotchi', 'concierto.png', 'concierto', 'pixel'),
    ('tamagotchi', 'pesca.png', 'pesca', 'pixel'),
    ('tamagotchi', 'mates.png', 'mates', 'pixel'),
    ('roulette', '0011_wheel-general-5-png.png', 'wheel', 'foto'),
    ('roulette', '0042_mlg-title-2-comprimida-jpg.jpg', 'mlg', 'foto'),
    ('roulette', '0031_mini-1-png.png', 'mini', 'foto'),
    ('roulette', '0039_plague-back-png.png', 'plague', 'foto'),
    ('roulette', '0015_keeps-15-png.png', 'keeps', 'foto'),
    ('roulette', '0020_wheel-death-6-png.png', 'death', 'foto'),
    ('roulette', '0081_wheel-dragon-combat-5-png.png', 'dragon', 'foto'),
    ('roulette', '0000_book-page-1-png.png', 'book', 'foto'),
]


def save_photo(im, dest, width, alpha=False):
    im = im.convert('RGBA' if alpha else 'RGB')
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.save(dest, 'WEBP', quality=80, method=6)
    return im.size


def main():
    sizes = {}
    for folder, src, name, kind in IMAGES:
        im = Image.open(RAW / folder / src)
        d = OUT / 'img' / folder
        d.mkdir(parents=True, exist_ok=True)
        if kind == 'pixel':
            big = im.convert('RGB').resize((im.width * 2, im.height * 2), Image.NEAREST)
            big.save(d / f'{name}.png', optimize=True)
            sizes[f'{folder}/{name}.png'] = big.size
        elif kind == 'icono':
            ic = im.convert('RGBA').resize((256, 256), Image.LANCZOS)
            ic.save(d / f'{name}.png', optimize=True)
            sizes[f'{folder}/{name}.png'] = ic.size
        else:
            # 'recorte' conserva la transparencia (el huevo sin la mesa de fondo)
            alpha = kind == 'recorte'
            sizes[f'{folder}/{name}.webp'] = save_photo(im, d / f'{name}.webp', 1600, alpha)
            sizes[f'{folder}/{name}-sm.webp'] = save_photo(im, d / f'{name}-sm.webp', 760, alpha)

    # avatar: la misma foto de perfil de GitHub (fondo granate); la web la recorta en circulo
    face = Image.open(RAW / 'avatar' / 'perfil_granate.png').convert('RGB')
    d = OUT / 'img'
    face.resize((512, 512), Image.LANCZOS).save(d / 'avatar.png', optimize=True)
    sizes['avatar.png'] = (512, 512)
    face.resize((96, 96), Image.LANCZOS).save(d / 'avatar-sm.png', optimize=True)
    # version redonda con fondo transparente, para el README del perfil de GitHub (alli no hay CSS)
    from PIL import ImageDraw as _D
    big = Image.new('L', (1024, 1024), 0); _D.Draw(big).ellipse((0, 0, 1023, 1023), fill=255)
    rnd = face.resize((400, 400), Image.LANCZOS).convert('RGBA'); rnd.putalpha(big.resize((400, 400), Image.LANCZOS))
    rnd.save(d / 'avatar-round.png', optimize=True)
    sizes['avatar-round.png'] = (400, 400)
    sizes['avatar-sm.png'] = (96, 96)
    face.resize((180, 180), Image.LANCZOS).save(OUT / 'apple-touch-icon.png', optimize=True)
    small = face.resize((64, 64), Image.LANCZOS).convert('RGBA')
    mask = Image.new('L', (256, 256), 0)
    from PIL import ImageDraw
    ImageDraw.Draw(mask).ellipse((0, 0, 255, 255), fill=255)
    small.putalpha(mask.resize((64, 64), Image.LANCZOS))
    small.save(OUT / 'favicon.png', optimize=True)

    fonts = OUT / 'fonts'
    fonts.mkdir(parents=True, exist_ok=True)
    for src, dst in (('DuckTapeDisplay.ttf', 'fredoka.woff2'),
                     ('DuckTapeText-Regular.ttf', 'nunito.woff2'),
                     ('DuckTapeText-Bold.ttf', 'nunito-bold.woff2')):
        f = TTFont(RAW / 'fonts' / src)
        f.flavor = 'woff2'
        f.save(fonts / dst)

    import json
    (ROOT / 'tools' / 'sizes.json').write_text(json.dumps(sizes, indent=1))
    print(f'{len(sizes)} imagenes')


if __name__ == '__main__':
    main()
