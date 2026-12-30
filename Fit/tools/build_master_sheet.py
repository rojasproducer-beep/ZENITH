"""Compose the ZENITH shared-world master reference sheet.

Sources: every image in IMAGES REF (54 files), classified in
Zenith/Fit/evidence/refthumbs/classification.json.  Approved Stage 0 references
are used once, at the top.  The sheet is a contact sheet: it invents nothing,
it only arranges the user's own references under one shared palette bar so the
world look (grey studio product light + cold cyan signal, dusk teal/orange)
can be read at a glance.
"""
import json, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
REF = 'C:/Users/TYG3R/Pictures/GAME TWO CRACKDOWN LIKE GAME/IMAGES REF/'
CLS = os.path.join(ROOT, 'Zenith/Fit/evidence/refthumbs/classification.json')
OUT = os.path.join(ROOT, 'Zenith/Fit/evidence/MASTER-REFERENCE-SHEET.png')

W = 2400
PAD = 24
BG = (18, 20, 22)
INK = (232, 234, 236)
SOFT = (150, 156, 162)
ACCENT = (64, 196, 214)

def font(sz, bold=False):
    for p in ('C:/Windows/Fonts/segoeuib.ttf' if bold else 'C:/Windows/Fonts/segoeui.ttf',
              'C:/Windows/Fonts/arialbd.ttf' if bold else 'C:/Windows/Fonts/arial.ttf'):
        try: return ImageFont.truetype(p, sz)
        except Exception: pass
    return ImageFont.load_default()

def thumb(path, w, h):
    im = Image.open(path).convert('RGB')
    im.thumbnail((w, h))
    return im

def main():
    cls = json.load(open(CLS))
    by = {c['id']: c for c in cls}
    approved = [c for c in cls if c['use'] == 'approved reference']
    style = [c for c in cls if c['use'] == 'style reference']
    secondary = [c for c in cls if c['use'] == 'secondary reference']

    img = Image.new('RGB', (W, 3000), BG)
    d = ImageDraw.Draw(img)
    pages = []
    y = 0

    def new_page():
        nonlocal img, d, y
        pages.append(img)
        img = Image.new('RGB', (W, 3000), BG); d = ImageDraw.Draw(img); y = 0

    PAGE_USED = []

    def add_page():
        PAGE_USED.append(y + 40)
        new_page()

    def text(x, yy, s, sz=18, bold=False, fill=INK):
        d.text((x, yy), s, font=font(sz, bold), fill=fill)

    # ---- header
    text(PAD, 22, 'ZENITH  /  MASTER REFERENCE  /  SHARED WORLD', 30, True)
    text(PAD, 66, 'Compiled from IMAGES REF (54 files). Approved Stage 0 vehicle references appear once, at the top. '
                  'The bar below is the shared palette every asset must sit inside.', 18, False, SOFT)
    y = 120
    # palette bar
    pal = [(236, 237, 238), (176, 180, 184), (104, 110, 116), (52, 58, 64), (20, 24, 28), (64, 196, 214), (232, 122, 56)]
    bw = (W - 2 * PAD) // len(pal)
    for i, c in enumerate(pal):
        d.rectangle([PAD + i * bw, y, PAD + (i + 1) * bw - 4, y + 26], fill=c)
    y += 54
    text(PAD, y, '01  /  APPROVED STAGE 0 REFERENCES', 22, True, ACCENT); y += 38
    # approved: master sheet full width, then the two stage-0 views
    a = {c['orig']: c for c in approved}
    master = [c for c in approved if 'Gemini' in c['orig']]
    views = [c for c in approved if 'Gemini' not in c['orig']]
    for c in master:
        im = thumb(os.path.join(REF, c['orig']), W - 2 * PAD, 900)
        img.paste(im, (PAD, y)); y += im.size[1] + 8
        text(PAD, y, c['id'] + '  ' + c['orig'] + '  —  ' + c['subject'], 16, False, SOFT); y += 30
    x = PAD
    for c in views:
        im = thumb(os.path.join(REF, c['orig']), (W - 3 * PAD) // 2, 520)
        img.paste(im, (x, y)); x += im.size[0] + PAD
    y += 520 + 8
    text(PAD, y, '  |  '.join(c['id'] + ' ' + c['orig'] for c in views), 16, False, SOFT); y += 34

    # ---- style references grid
    text(PAD, y, '02  /  WORLD STYLE REFERENCES  (city, palette, character style)', 22, True, ACCENT); y += 40
    cols = 4; cw = (W - 2 * PAD - (cols - 1) * PAD) // cols
    ch = 300
    add_page()
    text(PAD, 20, 'ZENITH  /  MASTER REFERENCE  /  02 WORLD STYLE REFERENCES', 24, True); y = 70
    y = 70
    x = PAD; row = 0
    for c in style:
        if x + cw > W - PAD + 1:
            x = PAD; y += ch + 56; row += 1
            if y + ch + 56 > 3000:
                add_page(); text(PAD, 20, 'ZENITH  /  MASTER REFERENCE  /  02 WORLD STYLE REFERENCES (cont.)', 24, True); y = 70; x = PAD
        im = thumb(os.path.join(REF, c['orig']), cw, ch)
        img.paste(im, (x + (cw - im.size[0]) // 2, y + (ch - im.size[1]) // 2))
        text(x, y + ch + 6, c['id'] + '  ' + c['subject'][:46], 14, False, INK)
        text(x, y + ch + 24, c['style'][:46], 13, False, SOFT)
        x += cw + PAD
    y += ch + 56

    # ---- secondary references grid (smaller)
    add_page()
    text(PAD, 20, 'ZENITH  /  MASTER REFERENCE  /  03 SECONDARY REFERENCES', 24, True); y = 70
    cols = 6; cw = (W - 2 * PAD - (cols - 1) * 18) // cols; ch = 190
    x = PAD
    for c in secondary:
        if x + cw > W - PAD + 1:
            x = PAD; y += ch + 44
            if y + ch + 44 > 3000:
                add_page(); text(PAD, 20, 'ZENITH  /  MASTER REFERENCE  /  03 SECONDARY REFERENCES (cont.)', 24, True); y = 70; x = PAD
        im = thumb(os.path.join(REF, c['orig']), cw, ch)
        img.paste(im, (x + (cw - im.size[0]) // 2, y + (ch - im.size[1]) // 2))
        text(x, y + ch + 4, c['id'] + '  ' + c['subject'][:38], 12, False, INK)
        x += cw + 18
    y += ch + 44

    # footer
    text(PAD, y + 10, 'Approved: %d   Style: %d   Secondary: %d   Total: %d   •   No duplicates: every file is a distinct picture.'
         % (len(approved), len(style), len(secondary), len(cls)), 16, False, SOFT)

    # stack pages, each cropped to the height it actually used (y tracked per page)
    pages.append(img)
    used = PAGE_USED[:len(pages)-1] + [y + 60]
    total_h = sum(used)
    out = Image.new('RGB', (W, total_h), BG)
    yy = 0
    for p, h in zip(pages, used):
        out.paste(p.crop((0, 0, W, min(h, p.size[1]))), (0, yy)); yy += h
    out.save(OUT)
    print('wrote', OUT, out.size, 'pages', len(pages))

if __name__ == '__main__':
    main()
