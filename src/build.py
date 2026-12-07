"""Build the site: reads src/ and assets/, writes everything GitHub Pages serves into docs/.

Run from the project root:   python3 src/build.py
Needs:                       pip install pillow
"""
import colorsys, hashlib, json, pathlib, sys
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, ASSETS, OUT = ROOT / 'src', ROOT / 'assets', ROOT / 'docs'
sys.path.insert(0, str(SRC))
from spots import SPOTS

# ---- settings -------------------------------------------------------------
SITE_URL = 'https://nponsa.github.io/advent/'  # public address, used for the link preview in LINE etc.
TRACK_URL = 'https://script.google.com/macros/s/AKfycbxL42xK3zHouRpow1ADRzNVLF3BbPolMeSuChmcW_48y250CCT4W1jasB0YrN-j_Igy/exec'           # Google Apps Script web-app URL (ends in /exec). Empty = no tracking at all. See tracking/apps-script.gs
PEEK = {"s": "fbcdb58297d2b9ab1c5967c137c2b3fd", "i": 200000, "h": "93aebf79fe091d0884e9bbbadf9a04f426dfa742dd9556ec81665d424c79a464"}              # scrambled peek password, set by running: python3 src/set_peek.py  (None = #peek is switched off)
SIZE_SCALE = 1.95        # multiply every number's size in spots.py (bigger = easier)
DARKEN = 0.48            # on light objects, number lightness = object lightness * DARKEN (lower = more contrast)
LIGHTEN = (1.8, 0.16)    # on dark objects, lightness * a + b (higher = more contrast)
ICON_CROP = (680, 918, 860, 1098)   # square of the illustration used as the app icon (the Tio's face)
PREVIEW_CROP = (0, 260, 1086, 830)  # area used for the link preview image
# ---------------------------------------------------------------------------

im = Image.open(ASSETS / 'scene.png').convert('RGB')
W, H = im.size


def blend_color(x, y, r=8):
    """Sample the pixels around (x, y) and return (text colour, outline colour) that blend in."""
    px = [im.getpixel((min(W - 1, max(0, x + dx)), min(H - 1, max(0, y + dy))))
          for dx in range(-r, r + 1, 2) for dy in range(-r, r + 1, 2)]
    px.sort(key=sum)
    R, G, B = px[len(px) // 2]                       # median colour under the number
    h, l, s = colorsys.rgb_to_hls(R / 255, G / 255, B / 255)
    light = l > 0.45
    outline = '#fff3d6' if light else '#2a1606'      # thin outline in the opposite tone
    l = l * DARKEN if light else min(0.92, l * LIGHTEN[0] + LIGHTEN[1])
    R, G, B = colorsys.hls_to_rgb(h, l, min(1, s * 1.05))
    return '#%02x%02x%02x' % (int(R * 255), int(G * 255), int(B * 255)), outline


spots = []
for d, (x, y, s, rot) in sorted(SPOTS.items()):
    c, o = blend_color(x, y)
    spots.append({'d': d, 'x': x, 'y': y, 's': round(s * SIZE_SCALE), 'r': rot, 'c': c, 'o': o})

OUT.mkdir(exist_ok=True)

# images
im.save(OUT / 'scene.jpg', 'JPEG', quality=86, optimize=True, progressive=True)
icon = im.crop(ICON_CROP)
for size, name in [(192, 'icon-192.png'), (512, 'icon-512.png'), (180, 'apple-touch-icon.png')]:
    icon.resize((size, size), Image.LANCZOS).quantize(colors=128, method=Image.MEDIANCUT).save(OUT / name, optimize=True)
im.crop(PREVIEW_CROP).resize((1200, 630), Image.LANCZOS).save(OUT / 'og.jpg', 'JPEG', quality=74, optimize=True)

# page
html = (SRC / 'template.html').read_text()
html = (html.replace('__DAYS__', (SRC / 'days.js').read_text())
            .replace('__I18N__', (SRC / 'i18n.js').read_text())
            .replace('__SPOTS__', json.dumps(spots))
            .replace('__W__', str(W)).replace('__H__', str(H))
            .replace('__SITE__', SITE_URL)
            .replace('__TRACK__', json.dumps(TRACK_URL))
            .replace('__PEEK__', json.dumps(PEEK)))
(OUT / 'index.html').write_text(html)

# sounds (fire crackling, page turn), copied as is
(OUT / 'fireplace.mp3').write_bytes((ASSETS / 'fireplace.mp3').read_bytes())
(OUT / 'page-turn.mp3').write_bytes((ASSETS / 'page-turn.mp3').read_bytes())   # played when changing page

# manifest (makes it installable)
(OUT / 'manifest.webmanifest').write_text((SRC / 'manifest.webmanifest').read_text())

# service worker: cache name changes whenever any served file changes, so phones refresh their saved copy
digest = hashlib.sha1()
for f in sorted(OUT.iterdir()):
    if f.name != 'sw.js':
        digest.update(f.read_bytes())
(OUT / 'sw.js').write_text((SRC / 'sw.js').read_text().replace('__VERSION__', digest.hexdigest()[:10]))

total = sum(f.stat().st_size for f in OUT.iterdir()) // 1024
print(f'Built docs/ ({total} KB): {", ".join(sorted(f.name for f in OUT.iterdir()))}')
