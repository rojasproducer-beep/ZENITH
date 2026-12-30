"""Stage 0 side-view measurement: reference S0-A vs render, in pixels and millimetres.

Run:  python Zenith/Fit/tools/measure.py <render.png> <out_prefix>
Reference is the approved V1.0 side view (ref1.png, 850x478, downscaled from
download.png 2048x1152).  Every number is derived from a threshold silhouette,
so the script is the evidence: no figure is typed in by hand.
"""
import sys, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont

REF = 'ref1.png'
W, H = 850, 478
# Metric scale is fixed by the handoff: Stage 0 target length 4.40 m.
TARGET_LEN_M = 4.40
TARGET_H_M = 1.45
TARGET_W_M = 2.00


def silhouette(path, thr=150):
    im = np.asarray(Image.open(path).convert('L').resize((W, H))).astype(float)
    return im < thr, im


def profile(mask):
    """top/bottom/left/right boundary of the silhouette, per column/row."""
    top = np.full(W, np.nan); bot = np.full(W, np.nan)
    for x in range(W):
        col = np.where(mask[:, x])[0]
        if len(col):
            top[x] = col.min(); bot[x] = col.max()
    return top, bot


def stats(path):
    mask, im = silhouette(path)
    top, bot = profile(mask)
    xs = np.where(~np.isnan(top))[0]
    x0, x1 = xs.min(), xs.max()
    ys = np.where(mask.sum(1) > 2)[0]
    y0, y1 = ys.min(), ys.max()
    # wheels: lowest point of the silhouette inside the front / rear half
    def ground(xa, xb):
        seg = bot[xa:xb]
        return np.nanmax(seg) if np.any(~np.isnan(seg)) else np.nan
    fg = ground(100, 300); rg = ground(640, 800)
    return dict(mask=mask, top=top, bot=bot, x0=int(x0), x1=int(x1), y0=int(y0), y1=int(y1),
                fg=float(fg), rg=float(rg))


def main(render, prefix):
    a = stats(REF); b = stats(render)
    px_per_m = (a['x1'] - a['x0']) / TARGET_LEN_M
    out = {}
    out['scale_px_per_m'] = px_per_m
    out['reference'] = {k: v for k, v in a.items() if k in ('x0', 'x1', 'y0', 'y1', 'fg', 'rg')}
    out['render'] = {k: v for k, v in b.items() if k in ('x0', 'x1', 'y0', 'y1', 'fg', 'rg')}
    # length and height in pixels -> mm at the reference scale
    out['length_px'] = dict(ref=a['x1'] - a['x0'], render=b['x1'] - b['x0'])
    out['length_mm_delta'] = (b['x1'] - b['x0'] - (a['x1'] - a['x0'])) / px_per_m * 1000
    out['height_px'] = dict(ref=a['y1'] - a['y0'], render=b['y1'] - b['y0'])
    out['height_mm_delta'] = (b['y1'] - b['y0'] - (a['y1'] - a['y0'])) / px_per_m * 1000
    out['ground_px'] = dict(ref=(a['fg'], a['rg']), render=(b['fg'], b['rg']))
    # top-line delta every 40 px across the body (render minus reference)
    cols = list(range(80, 760, 40))
    out['top_delta_px'] = {int(c): (None if (np.isnan(a['top'][c]) or np.isnan(b['top'][c])) else float(b['top'][c] - a['top'][c])) for c in cols}
    out['bot_delta_px'] = {int(c): (None if (np.isnan(a['bot'][c]) or np.isnan(b['bot'][c])) else float(b['bot'][c] - a['bot'][c])) for c in cols}
    out['top_delta_mm'] = {k: (None if v is None else round(v / px_per_m * 1000, 1)) for k, v in out['top_delta_px'].items()}
    out['bot_delta_mm'] = {k: (None if v is None else round(v / px_per_m * 1000, 1)) for k, v in out['bot_delta_px'].items()}
    json.dump(out, open(prefix + '.json', 'w'), indent=1)
    # overlay: reference silhouette in red, render silhouette in cyan
    img = Image.new('RGB', (W, H), (18, 18, 20))
    ra = np.asarray(img).copy()
    ra[a['mask']] = (255, 64, 64)
    rb = ra.copy()
    rb[b['mask']] = (0, 210, 220)
    both = a['mask'] & b['mask']
    rb[both] = (235, 235, 235)
    Image.fromarray(rb).save(prefix + '-overlay.png')
    # difference map: red = reference only, cyan = render only, white = shared
    return out


if __name__ == '__main__':
    r = main(sys.argv[1], sys.argv[2])
    for k in ('scale_px_per_m', 'length_px', 'length_mm_delta', 'height_px', 'height_mm_delta', 'ground_px', 'top_delta_mm', 'bot_delta_mm'):
        print(k, '=', r[k])
