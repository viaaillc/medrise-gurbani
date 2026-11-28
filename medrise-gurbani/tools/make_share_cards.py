"""Share cards: python3 tools/make_share_cards.py  ->  images/share/<slug>.jpg (1080 x 1350, for Instagram/Facebook).
Cover art + title only; no scripture text is drawn. Re-run after a new release, then commit the images."""
import json, pathlib
from PIL import Image, ImageDraw, ImageFont
ROOT = pathlib.Path(__file__).resolve().parent.parent
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"; FS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
NAVY, GOLD = (1, 34, 68), (212, 175, 55)
def wrap(d, text, font, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]
for s in json.load(open(ROOT / "data/shabads.json"))["shabads"]:
    src = next((p for p in (ROOT / "images" / f"{s['image_slug']}-1200.jpg", ROOT / "images" / f"{s['image_slug']}.jpg") if p.exists()), None)
    if not src: print("skip", s["slug"]); continue
    W, H = 1080, 1350
    card = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(card)
    for y in range(H):  # navy to deeper navy
        k = y / H; d.line([(0, y), (W, y)], fill=(int(1 + 5 * k), int(34 - 14 * k), int(68 - 20 * k)))
    art = Image.open(src).convert("RGB").resize((900, 900)); card.paste(art, (90, 70))
    d.rectangle([90, 70, 990, 970], outline=GOLD, width=4)
    f = ImageFont.truetype(FB, 54); y = 1010
    for ln in wrap(d, s["title"], f, 900)[:2]:
        d.text((W / 2, y), ln, font=f, fill="white", anchor="mm"); y += 66
    d.text((W / 2, 1240), "MEDRISE GURBANI", font=ImageFont.truetype(FB, 34), fill=GOLD, anchor="mm")
    d.text((W / 2, 1290), "med-rise.com/gurbani/shabads", font=ImageFont.truetype(FS, 28), fill=(200, 210, 225), anchor="mm")
    out = ROOT / "images" / "share"; out.mkdir(exist_ok=True); card.save(out / f"{s['slug']}.jpg", quality=88); print("ok", s["slug"])
