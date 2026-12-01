"""Genera sprites originales (64x64, 16 colores, índice 0 transparente) para el
minijuego de excavación de pokemon-fan-rom. Uso: python3 gen_mining_sprites.py <dir_salida>"""
import sys, math
from PIL import Image, ImageDraw

OUT = sys.argv[1]
S = 64
TRANSP = (0, 128, 128)
OUTLINE = (104, 88, 80)

def shade(c, f):
    return tuple(max(0, min(255, int(v * f))) for v in c)

def mask_from(draw_fn):
    m = Image.new('L', (S, S), 0)
    draw_fn(ImageDraw.Draw(m))
    return m

def inside(m, x, y):
    return 0 <= x < S and 0 <= y < S and m.getpixel((x, y)) > 0

def render(mask, base, details=None, detail_col=None, extra=None, outline=OUTLINE):
    """mask: L image; base: RGB; details: L image (lines drawn in detail_col);
    extra: list of (L image, RGB) painted on top."""
    hi, lo, hi2 = shade(base, 1.18), shade(base, 0.78), shade(base, 1.35)
    img = Image.new('RGB', (S, S), TRANSP)
    for y in range(S):
        for x in range(S):
            if not inside(mask, x, y):
                continue
            edge = any(not inside(mask, x + dx, y + dy) for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)))
            if edge:
                c = outline
            elif not inside(mask, x - 2, y - 2) or not inside(mask, x - 1, y - 2):
                c = hi
            elif not inside(mask, x + 2, y + 2) or not inside(mask, x + 1, y + 2):
                c = lo
            else:
                c = base
            img.putpixel((x, y), c)
    if details is not None:
        for y in range(S):
            for x in range(S):
                if details.getpixel((x, y)) and inside(mask, x, y) and img.getpixel((x, y)) != outline:
                    img.putpixel((x, y), detail_col or shade(base, 0.62))
    for em, col in (extra or []):
        for y in range(S):
            for x in range(S):
                if em.getpixel((x, y)) and inside(mask, x, y) and img.getpixel((x, y)) != outline:
                    img.putpixel((x, y), col)
    return img

def save(img, name):
    colors = [TRANSP] + sorted({c for c in img.getdata() if c != TRANSP})
    assert len(colors) <= 16, (name, len(colors))
    pal = []
    for c in colors:
        pal += list(c)
    pal += [0] * (768 - len(pal))
    p = Image.new('P', (S, S))
    p.putpalette(pal)
    idx = {c: i for i, c in enumerate(colors)}
    p.putdata([idx[c] for c in img.getdata()])
    p.save(f'{OUT}/{name}.png', transparency=None)

# ---------- Piedras evolutivas (gema facetada, 3x3 casillas) ----------
def gem(name, base, facet, sparkle=False):
    pts = [(14, 6), (34, 2), (46, 12), (46, 34), (34, 46), (12, 44), (4, 28), (6, 12)]
    m = mask_from(lambda d: d.polygon(pts, fill=255))
    det = mask_from(lambda d: [d.line(l, fill=255) for l in (
        [(14, 6), (20, 18)], [(34, 2), (30, 16)], [(46, 12), (36, 18)], [(6, 12), (20, 18)],
        [(20, 18), (30, 16)], [(30, 16), (36, 18)], [(36, 18), (34, 32)], [(20, 18), (18, 32)],
        [(18, 32), (34, 32)], [(18, 32), (12, 44)], [(34, 32), (34, 46)], [(34, 32), (46, 34)], [(18, 32), (4, 28)])])
    extra = []
    if sparkle:
        sp = mask_from(lambda d: [d.line(l, fill=255) for l in ([(24, 20), (24, 28)], [(20, 24), (28, 24)], [(38, 36), (38, 40)], [(36, 38), (40, 38)])])
        extra.append((sp, (255, 255, 255)))
    save(render(m, base, det, facet, extra), name)

gem('dawn_stone',  (96, 200, 168), (56, 136, 120))
gem('dusk_stone',  (88, 64, 112),  (48, 32, 72))
gem('shiny_stone', (224, 224, 232), (168, 168, 184), sparkle=True)

# ---------- Tablas (4x3 casillas, mismo molde, color por tipo) ----------
PLATES = {
    'flame_plate':  (240, 128, 48),  'splash_plate': (104, 144, 240), 'zap_plate':    (248, 208, 48),
    'meadow_plate': (120, 200, 80),  'icicle_plate': (152, 216, 216), 'fist_plate':   (192, 48, 40),
    'toxic_plate':  (160, 64, 160),  'earth_plate':  (224, 192, 104), 'sky_plate':    (168, 144, 240),
    'mind_plate':   (248, 88, 136),  'insect_plate': (168, 184, 32),  'stone_plate':  (184, 160, 56),
    'spooky_plate': (112, 88, 152),  'draco_plate':  (112, 56, 248),  'dread_plate':  (112, 88, 72),
    'iron_plate':   (184, 184, 208),
}
def plate(name, base):
    m = mask_from(lambda d: d.rounded_rectangle([2, 4, 61, 43], radius=6, fill=255))
    det = mask_from(lambda d: d.rounded_rectangle([8, 10, 55, 37], radius=4, outline=255))
    emb = mask_from(lambda d: d.ellipse([26, 17, 37, 30], outline=255))
    save(render(m, base, det, shade(base, 0.7), [(emb, shade(base, 1.3))]), name)
for n, c in PLATES.items():
    plate(n, c)

# ---------- Fósiles (losa de piedra con relieve) ----------
TAN = (176, 152, 104)
EMB = (136, 112, 72)

def slab(pts):
    return mask_from(lambda d: d.polygon(pts, fill=255))

def fossil_helix():
    m = slab([(10, 2), (40, 0), (58, 12), (62, 38), (50, 58), (22, 62), (4, 48), (0, 20)])
    def draw(d):
        cx, cy, r = 31, 31, 24.0
        pts = []
        for i in range(0, 720, 6):
            a = math.radians(i)
            rr = r * (1 - i / 760)
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        d.line(pts, fill=255, width=2)
    save(render(m, TAN, mask_from(draw), EMB), 'helix_fossil')

def fossil_dome():
    m = slab([(6, 10), (30, 2), (56, 8), (62, 34), (54, 54), (28, 60), (6, 52), (2, 30)])
    def draw(d):
        d.arc([12, 12, 52, 56], 180, 360, fill=255, width=2)
        d.line([(12, 34), (52, 34)], fill=255, width=2)
        for x in (22, 32, 42):
            d.line([(x, 16), (x, 33)], fill=255)
        d.ellipse([20, 38, 26, 44], outline=255); d.ellipse([38, 38, 44, 44], outline=255)
    save(render(m, TAN, mask_from(draw), EMB), 'dome_fossil')

def fossil_claw():
    m = slab([(8, 4), (44, 2), (60, 18), (58, 46), (40, 60), (12, 56), (2, 34)])
    def draw(d):
        for ox in (0, 12, 24):
            d.arc([10 + ox, 10, 30 + ox, 50], 200, 340, fill=255, width=3)
            d.line([(14 + ox, 22), (18 + ox, 48)], fill=255, width=2)
    save(render(m, TAN, mask_from(draw), EMB), 'claw_fossil')

def fossil_root():
    m = slab([(12, 2), (50, 6), (62, 28), (54, 56), (26, 62), (4, 50), (2, 18)])
    def draw(d):
        d.ellipse([22, 8, 42, 24], outline=255, width=2)
        for end in ((10, 52), (22, 58), (34, 56), (48, 50), (56, 36)):
            d.line([(32, 22), ((32 + end[0]) // 2 + 3, (22 + end[1]) // 2), end], fill=255, width=2)
    save(render(m, TAN, mask_from(draw), EMB), 'root_fossil')

def old_amber():
    m = mask_from(lambda d: d.polygon([(18, 4), (42, 2), (58, 16), (60, 40), (46, 58), (20, 60), (4, 44), (4, 18)], fill=255))
    bug = mask_from(lambda d: (d.ellipse([24, 22, 40, 40], fill=255), d.line([(20, 18), (44, 44)], fill=255, width=2),
                               d.line([(44, 18), (20, 44)], fill=255, width=2)))
    glint = mask_from(lambda d: d.line([(14, 16), (20, 10)], fill=255, width=2))
    save(render(m, (232, 152, 40), None, None, [(bug, (136, 72, 24)), (glint, (255, 232, 176))]), 'old_amber')

fossil_helix(); fossil_dome(); fossil_claw(); fossil_root(); old_amber()
print('ok')
