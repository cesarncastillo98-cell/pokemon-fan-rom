"""Sprites originales (estilo GBA) para la excavación de pokemon-fan-rom.

Misma construcción que v2 (mapa de alturas + luz arriba-izquierda), pero con
acabado tipo juego de Pokémon de GBA: rampas cortas de 3-4 tonos, sombreado
plano en bandas limpias sin tramado ni ruido, contorno oscuro de color y
brillos puntuales. Cada sprite: 64x64, máx. 16 colores, índice 0 transparente.

Uso: python3 gen_mining_sprites_v2.py <dir_salida> [dir_preview]
"""
import sys, math, colorsys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

OUT = sys.argv[1]
PREVIEW = sys.argv[2] if len(sys.argv) > 2 else None
S = 64
TRANSP = (0, 128, 128)
LIGHT = np.array([-0.55, -0.65, 0.85]); LIGHT /= np.linalg.norm(LIGHT)
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0 - 0.5
RNG = np.random.default_rng(1998)

# ---------------- utilidades ----------------
def poly_mask(pts, scale=1):
    m = Image.new('L', (S * scale, S * scale), 0)
    ImageDraw.Draw(m).polygon([(x * scale, y * scale) for x, y in pts], fill=255)
    if scale > 1:
        m = m.resize((S, S), Image.LANCZOS)
    return np.array(m) > 127

def draw_mask(fn, scale=4):
    """Dibuja en alta resolución y reduce: bordes más limpios."""
    m = Image.new('L', (S * scale, S * scale), 0)
    fn(ImageDraw.Draw(m), scale)
    m = m.resize((S, S), Image.LANCZOS)
    return np.array(m) > 110

def ramp(base, n=6, hue_shift=0.04, sat_boost=0.15, lo=0.38, hi=1.28):
    """Rampa de sombra a luz con tono desplazado (sombras frías, luces cálidas)."""
    r, g, b = [v / 255 for v in base]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    out = []
    for i in range(n):
        t = i / (n - 1)                       # 0 = sombra, 1 = luz
        hh = (h + hue_shift * (0.5 - t)) % 1.0 if s > 0.08 else h
        ss = min(1, max(0, s * (1 + sat_boost * (0.5 - t) * 2) - (0.25 * s * max(0, t - 0.75) * 4)))
        vv = min(1, v * (lo + (hi - lo) * t))
        out.append(tuple(int(c * 255) for c in colorsys.hsv_to_rgb(hh, ss, vv)))
    return out

def outline_color(rmp):
    r, g, b = rmp[0]
    return (int(r * 0.45), int(g * 0.4), int(b * 0.48))

def bevel_height(mask, width=5.0, power=0.6):
    d = ndimage.distance_transform_edt(mask)
    return np.clip(d / width, 0, 1) ** power

def normals(h, strength=6.0):
    gy, gx = np.gradient(ndimage.gaussian_filter(h, 0.6))
    n = np.dstack([-gx * strength, -gy * strength, np.ones_like(h)])
    return n / np.linalg.norm(n, axis=2, keepdims=True)

def lambert(h, strength=6.0, ambient=0.28):
    n = normals(h, strength)
    l = np.clip(n @ LIGHT, 0, 1)
    return ambient + (1 - ambient) * l

def quantize(v, levels, dither=0.55):
    """v en [0,1] -> índice de rampa con tramado ordenado."""
    yy, xx = np.mgrid[0:S, 0:S]
    t = v * (levels - 1) + BAYER[yy % 4, xx % 4] * dither
    return np.clip(np.round(t), 0, levels - 1).astype(int)

class Canvas:
    def __init__(self):
        self.px = np.zeros((S, S, 3), dtype=np.uint8)
        self.px[:] = TRANSP
        self.solid = np.zeros((S, S), bool)

    def paint(self, mask, rmp, value, dither=0.0):
        value = ndimage.gaussian_filter(np.clip(value, 0, 1), 0.9)
        idx = quantize(value, len(rmp), 0.0)
        idx = ndimage.median_filter(idx, size=3)   # quita píxeles sueltos (bandas limpias)
        cols = np.array(rmp, dtype=np.uint8)
        self.px[mask] = cols[idx[mask]]
        self.solid |= mask

    def put(self, mask, color):
        self.px[mask & self.solid] = color

    def outline(self, color, inner_light=None):
        m = self.solid
        out = m & ~ndimage.binary_erosion(m)
        self.px[out] = color
        if inner_light is not None:   # contorno interior claro arriba-izquierda
            sh = np.zeros_like(m); sh[1:, 1:] = m[:-1, :-1]
            edge_tl = m & ~out & ~sh
            self.px[edge_tl] = inner_light

    def save(self, name):
        img = Image.fromarray(self.px, 'RGB')
        colors = [TRANSP] + sorted({tuple(c) for c in self.px.reshape(-1, 3).tolist()} - {TRANSP})
        assert len(colors) <= 16, (name, len(colors))
        pal = [v for c in colors for v in c] + [0] * (768 - 3 * len(colors))
        p = Image.new('P', (S, S)); p.putpalette(pal)
        lut = {c: i for i, c in enumerate(colors)}
        p.putdata([lut[tuple(c)] for c in self.px.reshape(-1, 3).tolist()])
        p.save(f'{OUT}/{name}.png')
        RENDERED.append((name, img))

RENDERED = []

# ---------------- piedras evolutivas (gemas facetadas) ----------------
def gem(name, outer, base, glow=None, sparkles=(), inclusion=None):
    cx = sum(x for x, _ in outer) / len(outer); cy = sum(y for _, y in outer) / len(outer)
    inner = [(cx + (x - cx) * 0.42 - 2, cy + (y - cy) * 0.42 - 2) for x, y in outer]
    rmp = ramp(base, 5, hue_shift=0.05, lo=0.45, hi=1.35)
    c = Canvas()
    full = poly_mask(outer, 4)
    val = np.zeros((S, S))
    # facetas laterales
    n = len(outer)
    for i in range(n):
        a, b = outer[i], outer[(i + 1) % n]
        ia, ib = inner[i], inner[(i + 1) % n]
        fm = poly_mask([a, b, ib, ia], 4) & full
        mx, my = (a[0] + b[0]) / 2 - cx, (a[1] + b[1]) / 2 - cy
        ln = math.hypot(mx, my) or 1
        nrm = np.array([mx / ln * 0.75, my / ln * 0.75, 0.65]); nrm /= np.linalg.norm(nrm)
        lit = 0.18 + 0.82 * max(0, nrm @ LIGHT)
        yy, xx = np.mgrid[0:S, 0:S]
        grad = ((xx - cx) * -0.004 + (yy - cy) * -0.006)
        val[fm] = (lit + grad)[fm]
    # mesa superior
    tm = poly_mask(inner, 4) & full
    yy, xx = np.mgrid[0:S, 0:S]
    val[tm] = (0.78 - (yy - cy) * 0.012 - (xx - cx) * 0.006)[tm]
    if glow is not None:   # brillo interior
        d = np.hypot(xx - cx - 3, yy - cy - 3)
        val += np.clip(1 - d / 16, 0, 1) * glow
    c.paint(full, rmp, np.clip(val, 0, 1), dither=0.5)
    # aristas: líneas claras en las uniones de facetas superiores
    edges = draw_mask(lambda d, s: [d.line([(ia[0] * s, ia[1] * s), (a[0] * s, a[1] * s)], fill=255, width=s)
                                     for a, ia in zip(outer, inner) if (a[0] - cx) + (a[1] - cy) < 4], 4)
    c.put(edges & full & ~tm, rmp[-2])
    tedge = draw_mask(lambda d, s: d.polygon([(x * s, y * s) for x, y in inner], outline=255, width=s), 4)
    c.put(tedge & full, rmp[-1])
    if inclusion is not None:
        inclusion(c, rmp)
    for (x, y, r) in sparkles:
        sp = draw_mask(lambda d, s: (d.line([((x - r) * s, y * s), ((x + r) * s, y * s)], fill=255, width=s),
                                     d.line([(x * s, (y - r) * s), (x * s, (y + r) * s)], fill=255, width=s)), 4)
        c.put(sp, (255, 255, 255))
    c.outline(outline_color(rmp), inner_light=rmp[-1])
    c.save(name)

def dusk_inclusion(c, rmp):
    m = draw_mask(lambda d, s: d.ellipse([18 * s, 16 * s, 30 * s, 26 * s], fill=255), 4)
    c.put(m, (176, 120, 216))
    m2 = draw_mask(lambda d, s: d.ellipse([21 * s, 18 * s, 26 * s, 22 * s], fill=255), 4)
    c.put(m2, (232, 200, 248))

def dawn_inclusion(c, rmp):
    m = draw_mask(lambda d, s: d.polygon([(22 * s, 14 * s), (27 * s, 22 * s), (22 * s, 30 * s), (17 * s, 22 * s)], fill=255), 4)
    c.put(m, (216, 255, 232))

GEM_A = [(16, 4), (34, 2), (46, 10), (49, 28), (42, 44), (24, 48), (8, 40), (4, 20)]
GEM_B = [(20, 3), (38, 6), (48, 20), (44, 40), (30, 48), (12, 44), (3, 28), (8, 10)]
GEM_C = [(24, 2), (42, 8), (48, 26), (40, 44), (22, 48), (6, 38), (4, 18), (12, 6)]

# ---------------- losas de roca con fósil en relieve ----------------
ROCK = (150, 132, 112)
BONE = (222, 204, 164)

def rock_fossil(name, outer, fossil_fn, groove_fn=None, bone=BONE, rock=ROCK):
    c = Canvas()
    full = poly_mask(outer, 4)
    fos = draw_mask(fossil_fn, 4) & full
    grooves = draw_mask(groove_fn, 4) if groove_fn else np.zeros((S, S), bool)
    noise = ndimage.gaussian_filter(RNG.random((S, S)), 1.2)
    noise = (noise - noise.mean()) / (noise.std() + 1e-6)
    h = bevel_height(full, 6, 0.55) + noise * 0.0
    h += bevel_height(fos, 3.5, 0.7) * 0.55
    h -= ndimage.gaussian_filter(grooves.astype(float), 0.7) * 0.45
    light = lambert(h, strength=7)
    rr = ramp(rock, 3, hue_shift=0.03, lo=0.6, hi=1.12)
    br = ramp(bone, 4, hue_shift=0.05, lo=0.55, hi=1.1)
    c.paint(full & ~fos, rr, (light - 0.2) / 0.85, dither=0.6)
    c.paint(fos, br, (light - 0.15) / 0.85, dither=0.45)
    # grabado nítido estilo GBA: línea oscura + luz debajo a la derecha
    g = grooves & fos
    gs = np.zeros_like(g); gs[1:, 1:] = g[:-1, :-1]
    c.put(gs & fos & ~g, br[-1])
    c.put(g, br[0])
    # moteado de la roca
    # unas pocas grietas/piedritas en vez de ruido
    pebbles = draw_mask(lambda d, s: [d.ellipse([(x - 1.5) * s, (y - 1) * s, (x + 1.5) * s, (y + 1) * s], fill=255)
                                      for x, y in ((10, 20), (52, 48), (46, 10), (14, 46))], 4) & ~fos
    c.put(pebbles & ndimage.binary_erosion(full, iterations=2), rr[0])
    c.outline(outline_color(rr))
    c.save(name)

def helix_fossil(d, s):
    d.ellipse([10 * s, 9 * s, 54 * s, 53 * s], fill=255)
    d.polygon([(48 * s, 40 * s), (58 * s, 52 * s), (44 * s, 50 * s)], fill=255)

def helix_grooves(d, s):
    cx, cy = 31 * s, 30 * s
    pts = []
    for i in range(0, 900, 4):
        a = math.radians(i)
        r = (21 - i / 900 * 19) * s
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.line(pts, fill=255, width=int(1.6 * s))
    for k in range(0, 360, 30):   # costillas
        a = math.radians(k)
        d.line([(cx + 15 * s * math.cos(a), cy + 15 * s * math.sin(a)),
                (cx + 21 * s * math.cos(a), cy + 21 * s * math.sin(a))], fill=255, width=s)

def dome_fossil(d, s):
    d.pieslice([8 * s, 8 * s, 56 * s, 62 * s], 180, 360, fill=255)
    d.rectangle([8 * s, 34 * s, 56 * s, 40 * s], fill=255)

def dome_grooves(d, s):
    for x in (20, 32, 44):
        d.line([(x * s, 14 * s), (x * s, 33 * s)], fill=255, width=int(1.5 * s))
    d.arc([14 * s, 14 * s, 50 * s, 56 * s], 180, 360, fill=255, width=int(1.4 * s))
    d.line([(8 * s, 35 * s), (56 * s, 35 * s)], fill=255, width=int(1.5 * s))
    for x in (22, 42):
        d.ellipse([(x - 3) * s, 42 * s, (x + 3) * s, 48 * s], fill=255)

def claw_fossil(d, s):
    for ox, oy in ((0, 0), (14, -4), (28, 2)):
        d.polygon([((12 + ox) * s, (54 + oy) * s), ((10 + ox) * s, (30 + oy) * s), ((16 + ox) * s, (12 + oy) * s),
                   ((26 + ox) * s, (6 + oy) * s), ((22 + ox) * s, (20 + oy) * s), ((22 + ox) * s, (54 + oy) * s)], fill=255)
    d.rectangle([10 * s, 46 * s, 52 * s, 58 * s], fill=255)

def claw_grooves(d, s):
    for ox, oy in ((0, 0), (14, -4), (28, 2)):
        d.line([((17 + ox) * s, (22 + oy) * s), ((16 + ox) * s, (44 + oy) * s)], fill=255, width=s)
    d.line([(12 * s, 48 * s), (50 * s, 48 * s)], fill=255, width=s)

def root_fossil(d, s):
    d.ellipse([20 * s, 6 * s, 44 * s, 26 * s], fill=255)
    for end in ((8, 54), (20, 60), (32, 58), (46, 56), (58, 44)):
        mid = ((32 + end[0]) / 2 + 3, (20 + end[1]) / 2)
        d.line([(32 * s, 20 * s), (mid[0] * s, mid[1] * s), (end[0] * s, end[1] * s)], fill=255, width=int(4.5 * s), joint='curve')

def root_grooves(d, s):
    d.arc([24 * s, 10 * s, 40 * s, 22 * s], 200, 340, fill=255, width=s)
    d.line([(26 * s, 16 * s), (38 * s, 16 * s)], fill=255, width=s)

# ---------------- ámbar ----------------
def old_amber(name):
    c = Canvas()
    outer = [(20, 3), (42, 2), (57, 14), (61, 36), (50, 56), (26, 61), (7, 50), (3, 26), (8, 10)]
    full = poly_mask(outer, 4)
    h = bevel_height(full, 14, 0.5)
    yy, xx = np.mgrid[0:S, 0:S]
    core = np.clip(1 - np.hypot(xx - 34, yy - 36) / 26, 0, 1)
    val = lambert(h, 5, 0.35) * 0.55 + core * 0.55
    rmp = ramp((228, 140, 32), 5, hue_shift=0.03, lo=0.45, hi=1.25)
    c.paint(full, rmp, np.clip(val, 0, 1), dither=0.5)
    # insecto atrapado (silueta original)
    body = draw_mask(lambda d, s: (d.ellipse([27 * s, 24 * s, 37 * s, 46 * s], fill=255),
                                   d.ellipse([28 * s, 18 * s, 36 * s, 26 * s], fill=255),
                                   [d.line([(32 * s, 32 * s), (x * s, y * s)], fill=255, width=s) for x, y in
                                    ((18, 26), (46, 26), (16, 38), (48, 38), (20, 50), (44, 50))]), 4)
    wings = draw_mask(lambda d, s: (d.ellipse([14 * s, 20 * s, 30 * s, 30 * s], fill=255),
                                    d.ellipse([34 * s, 20 * s, 50 * s, 30 * s], fill=255)), 4)
    c.put(wings & ~body, rmp[4])
    c.put(body, (112, 56, 24))
    eye = draw_mask(lambda d, s: d.ellipse([29 * s, 20 * s, 31 * s, 22 * s], fill=255), 4)
    c.put(eye, (180, 96, 40))
    spec = draw_mask(lambda d, s: (d.arc([10 * s, 8 * s, 40 * s, 38 * s], 200, 250, fill=255, width=2 * s),
                                   d.ellipse([12 * s, 30 * s, 15 * s, 33 * s], fill=255)), 4)
    c.put(spec, (255, 244, 208))
    c.outline(outline_color(rmp))
    c.save(name)

# ---------------- tablas ----------------
PLATES = {
    'flame_plate':  (232, 112, 40),  'splash_plate': (80, 128, 232),  'zap_plate':    (240, 200, 40),
    'meadow_plate': (96, 184, 64),   'icicle_plate': (136, 208, 216), 'fist_plate':   (184, 48, 40),
    'toxic_plate':  (152, 64, 160),  'earth_plate':  (208, 176, 96),  'sky_plate':    (152, 136, 232),
    'mind_plate':   (240, 80, 128),  'insect_plate': (160, 176, 32),  'stone_plate':  (176, 152, 64),
    'spooky_plate': (104, 80, 152),  'draco_plate':  (104, 56, 232),  'dread_plate':  (104, 80, 64),
    'iron_plate':   (176, 176, 200),
}

def emblem(kind):
    """Símbolos originales sencillos, uno por tipo (centrados en ~32,24)."""
    def f(d, s):
        P = lambda pts: d.polygon([(x * s, y * s) for x, y in pts], fill=255)
        E = lambda b: d.ellipse([v * s for v in b], fill=255)
        L = lambda pts, w=3: d.line([(x * s, y * s) for x, y in pts], fill=255, width=int(w * s), joint='curve')
        if kind == 'flame':  P([(32, 12), (39, 24), (37, 33), (32, 36), (27, 33), (25, 25), (29, 21)])
        if kind == 'splash': (P([(32, 12), (38, 25), (26, 25)]), E([26, 20, 38, 35]))
        if kind == 'zap':    P([(34, 11), (26, 25), (31, 25), (28, 37), (38, 21), (33, 21), (36, 11)])
        if kind == 'meadow': (P([(24, 34), (26, 22), (36, 13), (40, 16), (36, 28)]),)
        if kind == 'icicle': [L([(32 + 9 * math.cos(math.radians(a)), 24 + 9 * math.sin(math.radians(a))),
                                 (32 - 9 * math.cos(math.radians(a)), 24 - 9 * math.sin(math.radians(a)))], 2.5) for a in (90, 30, 150)]
        if kind == 'fist':   (E([24, 16, 40, 32]), d.rectangle([26 * s, 30 * s, 38 * s, 36 * s], fill=255))
        if kind == 'toxic':  (E([25, 17, 39, 31]), E([22, 28, 28, 34]), E([36, 12, 41, 17]))
        if kind == 'earth':  P([(20, 34), (28, 18), (32, 24), (36, 16), (44, 34)])
        if kind == 'sky':    P([(20, 30), (32, 14), (44, 30), (38, 28), (32, 34), (26, 28)])
        if kind == 'mind':   (E([20, 17, 44, 31]),)
        if kind == 'insect': (E([27, 14, 37, 36]), [L([(32, y), (x, y + dy)], 2) for y in (20, 26) for x, dy in ((22, -3), (42, -3))])
        if kind == 'stone':  P([(26, 14), (38, 14), (43, 24), (38, 34), (26, 34), (21, 24)])
        if kind == 'spooky': (E([24, 13, 40, 29]), P([(24, 22), (40, 22), (40, 36), (36, 32), (32, 36), (28, 32), (24, 36)]))
        if kind == 'draco':  P([(22, 14), (32, 22), (42, 14), (38, 36), (32, 28), (26, 36)])
        if kind == 'dread':  (E([22, 14, 42, 34]),)
        if kind == 'iron':   (E([24, 16, 40, 32]), [d.rectangle([(32 + 9 * math.cos(math.radians(a)) - 2.5) * s,
                                                                  (24 + 9 * math.sin(math.radians(a)) - 2.5) * s,
                                                                  (32 + 9 * math.cos(math.radians(a)) + 2.5) * s,
                                                                  (24 + 9 * math.sin(math.radians(a)) + 2.5) * s], fill=255)
                                                     for a in range(0, 360, 60)])
    return f

def emblem_cut(kind):
    """Partes que se 'restan' al emblema (huecos)."""
    def f(d, s):
        E = lambda b: d.ellipse([v * s for v in b], fill=255)
        if kind == 'mind':  E([28, 20, 36, 28])
        if kind == 'dread': E([28, 12, 46, 30])
        if kind == 'iron':  E([28, 20, 36, 28])
        if kind == 'flame': d.polygon([(32 * s, 24 * s), (35 * s, 30 * s), (32 * s, 33 * s), (29 * s, 30 * s)], fill=255)
    return f

def plate(name, base):
    kind = name.split('_')[0]
    c = Canvas()
    rmp = ramp(base, 4, hue_shift=0.04, lo=0.5, hi=1.28)
    full = draw_mask(lambda d, s: d.rounded_rectangle([1 * s, 3 * s, 62 * s, 46 * s], radius=6 * s, fill=255), 4)
    face = ndimage.binary_erosion(full, iterations=3)
    c.paint(full, rmp, np.full((S, S), 0.67))
    # bisel: claro arriba-izquierda, oscuro abajo-derecha
    yy, xx = np.mgrid[0:S, 0:S]
    rim = full & ~face
    c.put(rim & ((yy < 12) | (xx < 10)) & ~((yy > 38) & (xx > 8)), rmp[3])
    c.put(rim & ((yy > 38) | (xx > 53)) & ~((yy < 10) & (xx < 56)), rmp[1])
    # surco del marco: línea oscura + luz debajo
    frame = draw_mask(lambda d, s: d.rounded_rectangle([7 * s, 9 * s, 56 * s, 40 * s], radius=3 * s, outline=255, width=s), 4)
    fs = np.zeros_like(frame); fs[1:, 1:] = frame[:-1, :-1]
    c.put(fs & face & ~frame, rmp[3])
    c.put(frame, rmp[1])
    # emblema en relieve
    emb = draw_mask(emblem(kind), 4) & ~draw_mask(emblem_cut(kind), 4)
    up = np.zeros_like(emb); up[1:, 1:] = emb[:-1, :-1]
    dn = np.zeros_like(emb); dn[:-1, :-1] = emb[1:, 1:]
    c.put(up & ~emb, rmp[1])
    c.put(emb, rmp[2])
    c.put(emb & ~up, rmp[3])
    c.put(emb & ~dn, rmp[0])
    # destello y remaches
    c.put(draw_mask(lambda d, s: d.line([(10 * s, 7 * s), (22 * s, 7 * s)], fill=255, width=s), 4), (255, 255, 255))
    for x, y in ((11, 13), (52, 13), (11, 36), (52, 36)):
        c.put(draw_mask(lambda d, s: d.rectangle([x * s, y * s, (x + 1) * s, (y + 1) * s], fill=255), 4), rmp[0])
    c.outline(outline_color(rmp))
    c.save(name)

# ---------------- generar ----------------
gem('dawn_stone',  GEM_A, (72, 184, 152), glow=0.25, sparkles=((38, 14, 2),), inclusion=dawn_inclusion)
gem('dusk_stone',  GEM_B, (72, 48, 104),  glow=0.15, inclusion=dusk_inclusion)
gem('shiny_stone', GEM_C, (216, 216, 232), glow=0.2, sparkles=((20, 16, 3), (38, 34, 2), (14, 32, 1)))

rock_fossil('helix_fossil', [(12, 4), (40, 1), (58, 12), (62, 36), (54, 58), (28, 62), (6, 52), (1, 26)], helix_fossil, helix_grooves)
rock_fossil('dome_fossil',  [(6, 10), (30, 1), (56, 6), (62, 34), (56, 56), (30, 62), (6, 54), (1, 30)], dome_fossil, dome_grooves)
rock_fossil('claw_fossil',  [(6, 4), (46, 1), (62, 16), (61, 46), (44, 62), (10, 61), (1, 36)], claw_fossil, claw_grooves)
rock_fossil('root_fossil',  [(12, 2), (52, 4), (62, 26), (60, 56), (28, 62), (3, 56), (1, 18)], root_fossil, root_grooves)
old_amber('old_amber')

# ---------------- Cráneo y Coraza (rediseño propio, reemplaza los de la base) ----------------
def skull_fossil(d, s):
    # cráneo de dinosaurio de perfil: bóveda gruesa a la izquierda, hocico a la derecha
    d.ellipse([6 * s, 8 * s, 40 * s, 44 * s], fill=255)
    d.polygon([(26 * s, 18 * s), (52 * s, 24 * s), (58 * s, 34 * s), (54 * s, 44 * s), (24 * s, 46 * s)], fill=255)
    d.polygon([(22 * s, 42 * s), (52 * s, 44 * s), (48 * s, 52 * s), (24 * s, 54 * s)], fill=255)   # mandíbula

def skull_grooves(d, s):
    d.ellipse([28 * s, 24 * s, 38 * s, 33 * s], fill=255)            # cuenca del ojo
    d.ellipse([50 * s, 30 * s, 53 * s, 33 * s], fill=255)            # fosa nasal
    d.arc([10 * s, 12 * s, 36 * s, 40 * s], 150, 300, fill=255, width=s)   # contorno de la bóveda
    d.line([(24 * s, 44 * s), (54 * s, 43 * s)], fill=255, width=s)  # línea de la boca
    for x in (30, 36, 42, 48):                                        # dientes
        d.polygon([(x * s, 43 * s), ((x + 3) * s, 43 * s), ((x + 1.5) * s, 47 * s)], fill=255)

def armor_fossil(d, s):
    # placa frontal tipo escudo con dos cuernos superiores
    d.polygon([(6 * s, 6 * s), (18 * s, 14 * s), (32 * s, 10 * s), (46 * s, 14 * s), (58 * s, 6 * s),
               (56 * s, 30 * s), (46 * s, 50 * s), (32 * s, 58 * s), (18 * s, 50 * s), (8 * s, 30 * s)], fill=255)

def armor_grooves(d, s):
    # escamas: tres filas de placas
    d.line([(10 * s, 24 * s), (32 * s, 19 * s), (54 * s, 24 * s)], fill=255, width=s)
    d.line([(12 * s, 36 * s), (32 * s, 31 * s), (52 * s, 36 * s)], fill=255, width=s)
    d.line([(20 * s, 47 * s), (32 * s, 43 * s), (44 * s, 47 * s)], fill=255, width=s)
    for x in (21, 43):
        d.line([(x * s, 13 * s), (x * s, 46 * s)], fill=255, width=s)
    d.line([(32 * s, 11 * s), (32 * s, 56 * s)], fill=255, width=s)

rock_fossil('skull_fossil', [(8, 6), (38, 1), (60, 12), (62, 40), (50, 62), (18, 62), (2, 44), (2, 18)], skull_fossil, skull_grooves)
rock_fossil('armor_fossil', [(4, 8), (30, 0), (58, 6), (63, 34), (52, 62), (12, 62), (1, 36)], armor_fossil, armor_grooves)
for n, col in PLATES.items():
    plate(n, col)

if PREVIEW:
    cols, sc = 8, 3
    rows = (len(RENDERED) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * 64 * sc, rows * 64 * sc), (56, 52, 60))
    for i, (n, img) in enumerate(RENDERED):
        a = np.array(img); a[(a == TRANSP).all(axis=2)] = (56, 52, 60)
        sheet.paste(Image.fromarray(a).resize((64 * sc, 64 * sc), Image.NEAREST), ((i % cols) * 64 * sc, (i // cols) * 64 * sc))
    sheet.save(PREVIEW)
print('ok', len(RENDERED))
