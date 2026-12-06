"""產生 PWA 圖示（icons/*.png）。需要 Pillow。只在要換圖示時執行。"""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "icons"); os.makedirs(OUT, exist_ok=True)
FONT = next(p for p in [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"] if os.path.exists(p))
BLUE, DARK, WHITE, GOLD = (31, 78, 121), (23, 61, 96), (255, 255, 255), (255, 205, 68)

def make(size, safe=1.0, rounded=False):
    S = size * 4
    img = Image.new("RGBA", (S, S), BLUE + (255,))
    d = ImageDraw.Draw(img)
    # 底部較深的色帶，增加層次
    d.rectangle([0, int(S * .70), S, S], fill=DARK)
    c = S / 2
    u = S * safe
    f1 = ImageFont.truetype(FONT, int(u * .46))
    f2 = ImageFont.truetype(FONT, int(u * .14))
    b = d.textbbox((0, 0), "B2", font=f1)
    d.text((c - (b[0] + b[2]) / 2, c - u * .12 - (b[1] + b[3]) / 2), "B2", font=f1, fill=WHITE)
    t = "DEUTSCH"
    b2 = d.textbbox((0, 0), t, font=f2)
    d.text((c - (b2[0] + b2[2]) / 2, c + u * .27 - (b2[1] + b2[3]) / 2), t, font=f2, fill=GOLD)
    if rounded:
        m = Image.new("L", (S, S), 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * .22), fill=255)
        img.putalpha(m)
    return img.resize((size, size), Image.LANCZOS)

make(192, .88, True).save(os.path.join(OUT, "icon-192.png"))
make(512, .88, True).save(os.path.join(OUT, "icon-512.png"))
make(512, .62).save(os.path.join(OUT, "icon-maskable-512.png"))   # 滿版＋內縮安全區（Android 會自己裁形狀）
make(180, .88).save(os.path.join(OUT, "apple-touch-icon.png"))    # iOS 自己加圓角，不要預先裁
make(32, .9, True).save(os.path.join(OUT, "favicon-32.png"))
print(sorted(os.listdir(OUT)))
