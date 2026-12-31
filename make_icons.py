"""アイコン一式をコードで描いて icons/ に出力する（要 Pillow）: python3 make_icons.py"""
from pathlib import Path
from PIL import Image, ImageDraw

BG = (20, 22, 31)
OUT = Path(__file__).parent / "icons"

def draw(size=1024):
    img = Image.new("RGB", (size, size), BG)
    d = ImageDraw.Draw(img)
    u = size / 6
    # 縮む枠
    d.rounded_rectangle([u*0.6, u*0.6, u*5.4, u*5.4], radius=u*0.2, outline=(255, 255, 255), width=int(u*0.14))
    blocks = [((255,111,145), [(1,3),(1,4),(2,4),(3,4)]),
              ((77,212,172), [(3,1),(4,1),(3,2),(4,2)]),
              ((255,224,102), [(2,3),(3,3)])]
    for color, cells in blocks:
        for x, y in cells:
            d.rounded_rectangle([x*u+u*0.05, y*u+u*0.05, (x+1)*u-u*0.05, (y+1)*u-u*0.05], radius=u*0.1, fill=color)
    return img

def save(size, name):
    draw().resize((size, size), Image.LANCZOS).save(OUT / name)

def maskable(size):
    canvas = Image.new("RGB", (size, size), BG)
    inner = int(size * 0.78)
    canvas.paste(draw().resize((inner, inner), Image.LANCZOS), ((size-inner)//2,)*2)
    canvas.save(OUT / f"icon-maskable-{size}.png")

OUT.mkdir(exist_ok=True)
for s in (32, 64):
    save(s, f"favicon-{s}.png")
save(180, "apple-touch-icon.png")
for s in (48, 72, 96, 128, 144, 152, 168, 192, 256, 384, 512):
    save(s, f"icon-{s}.png")
for s in (192, 512):
    maskable(s)
social = Image.new("RGB", (1024, 512), BG)
social.paste(draw().resize((512, 512), Image.LANCZOS), (256, 0))
social.save(OUT / "social-1024x512.png")
