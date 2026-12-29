#!/usr/bin/env python3
"""Generate Lunar-style fallback icons using a real Lunar icon as the visual template.
Missing appfilter entries get the same pale blue/white gradient tile, soft gloss,
rounded silhouette and blue-gray minimalist monogram. Existing PNGs are never changed.
"""
import re, hashlib, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

ROOT = Path(__file__).resolve().parents[1]
XML = ROOT / "app/src/main/res/xml/appfilter.xml"
OUT = ROOT / "app/src/main/res/drawable-nodpi"
OUT.mkdir(parents=True, exist_ok=True)
text = XML.read_text(encoding="utf-8")
items = re.findall(r'<item\s+component="ComponentInfo\{([^/]+)/[^}]+\}"\s+drawable="([^"]+)"', text)
SIZE = 300
# Use an actual Lunar icon as the style reference. Blur removes its logo while retaining
# the original palette and broad lighting; a soft top-to-bottom gradient stabilizes it.
reference_path = OUT / "com_android_providers_downloads.png"
if not reference_path.exists():
    reference_path = next(iter(OUT.glob('*.png')), None)
if reference_path:
    ref = Image.open(reference_path).convert('RGBA').resize((SIZE, SIZE), Image.Resampling.LANCZOS)
    blurred = ref.filter(ImageFilter.GaussianBlur(24))
    # Keep the reference's light blue/white mood, but smooth out logo remnants.
    tint = Image.new('RGBA', (SIZE, SIZE), (235, 244, 255, 255))
    base = Image.blend(blurred, tint, 0.30).filter(ImageFilter.GaussianBlur(5))
else:
    base = Image.new('RGBA', (SIZE, SIZE), (235, 244, 255, 255))
    d = ImageDraw.Draw(base)
    for y in range(SIZE):
        c = int(249 - 24*y/SIZE)
        d.line((0,y,SIZE,y), fill=(c, min(255,c+3), 255,255))
# Slightly boost luminance and add soft highlight like the original Lunar tiles.
pix = base.load()
for y in range(SIZE):
    lift = int(10 * (1-y/SIZE))
    for x in range(SIZE):
        r,g,b,a = pix[x,y]
        pix[x,y] = (min(255,r+lift), min(255,g+lift), min(255,b+lift), a)
# Match rounded-square silhouette and clean edge.
mask = Image.new('L',(SIZE,SIZE),0)
ImageDraw.Draw(mask).rounded_rectangle((2,2,SIZE-3,SIZE-3), radius=66, fill=255)
base.putalpha(mask)
try:
    font_path = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    font = ImageFont.truetype(font_path, 104)
except OSError:
    font = ImageFont.load_default()
made = 0
for package, drawable in items:
    target = OUT / f'{drawable}.png'
    if target.exists():
        continue
    tail = package.split('.')[-1]
    parts = [part for part in re.split(r'[^A-Za-z0-9]+', tail) if part]
    letters = ''.join(part[0] for part in parts)[:2].upper() or (tail[:1] or '?').upper()
    im = base.copy()
    # Tiny individualized light/blue shift, deliberately restrained to preserve Lunar's style.
    digest = hashlib.sha256(package.encode('utf-8')).digest()
    overlay = Image.new('RGBA',(SIZE,SIZE),(180+digest[0]%35,205+digest[1]%25,245,0))
    overlay.putalpha(mask.point(lambda a: int(a*0.08)))
    im = Image.alpha_composite(im, overlay)
    draw = ImageDraw.Draw(im)
    box = draw.textbbox((0,0), letters, font=font, stroke_width=0)
    tw, th = box[2]-box[0], box[3]-box[1]
    x = (SIZE-tw)/2-box[0]
    y = (SIZE-th)/2-box[1]-3
    # Subtle shadow then the same blue-gray logo treatment as the pack.
    draw.text((x+1,y+3), letters, font=font, fill=(45,76,125,55))
    draw.text((x,y), letters, font=font, fill=(65,103,158,235), stroke_width=1, stroke_fill=(255,255,255,85))
    im.save(target)
    made += 1
print(f'Lunar-style fallback icons generated: {made}')
