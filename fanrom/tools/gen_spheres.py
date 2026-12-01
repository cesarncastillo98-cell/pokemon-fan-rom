"""Gráficos originales (estilo GBA) de las 4 Esferas de pokemon-fan-rom.

Genera:
- graphics/items/icons/sphere.png               ícono de mochila 24x24 (índices compartidos)
- graphics/items/icon_palettes/<color>_sphere.pal  paleta JASC de cada color
- graphics/mining_minigame/items/<color>_sphere.png  sprite de excavación 64x64 (orbe de 2x2 casillas)

Uso: python3 gen_spheres.py <raíz del repositorio>
"""
import sys, os, colorsys
import numpy as np
from PIL import Image

ROOT = sys.argv[1]
TRANSP = (0, 128, 128)
COLORS = {
    'red':    (224, 64, 56),
    'blue':   (64, 112, 232),
    'green':  (72, 184, 80),
    'yellow': (240, 200, 48),
}

def ramp(base, n=4, lo=0.5, hi=1.3, hue_shift=0.04):
    r, g, b = [v / 255 for v in base]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    out = []
    for i in range(n):
        t = i / (n - 1)
        hh = (h + hue_shift * (0.5 - t)) % 1
        ss = max(0, min(1, s * (1.15 - 0.45 * t)))
        vv = min(1, v * (lo + (hi - lo) * t))
        out.append(tuple(int(c * 255) for c in colorsys.hsv_to_rgb(hh, ss, vv)))
    return out

def palette_for(base):
    """Índices: 0 transp., 1 contorno, 2-5 rampa sombra->luz, 6 brillo blanco, 7 núcleo."""
    rmp = ramp(base)
    r, g, b = rmp[0]
    outline = (int(r * 0.45), int(g * 0.4), int(b * 0.5))
    core = ramp(base, 4, lo=0.9, hi=1.45)[3]
    return [TRANSP, outline] + rmp + [(255, 255, 255), core] + [(0, 0, 0)] * 8

def orb_indices(size, cx, cy, r):
    """Mapa de índices de un orbe con luz arriba-izquierda, bandas limpias (estilo GBA)."""
    idx = np.zeros((size, size), dtype=np.uint8)
    yy, xx = np.mgrid[0:size, 0:size] + 0.5
    d = np.hypot(xx - cx, yy - cy)
    inside = d <= r
    # normal de una esfera
    nz = np.sqrt(np.clip(1 - (d / r) ** 2, 0, 1))
    nx, ny = (xx - cx) / r, (yy - cy) / r
    L = np.array([-0.55, -0.65, 0.85]); L /= np.linalg.norm(L)
    lit = np.clip(nx * L[0] + ny * L[1] + nz * L[2], 0, 1)
    band = np.clip((lit * 4).astype(int), 0, 3)          # 4 tonos
    idx[inside] = 2 + band[inside]
    # núcleo brillante interior (las esferas brillan)
    core = np.hypot(xx - (cx - r * 0.15), yy - (cy - r * 0.1)) <= r * 0.32
    idx[core & inside] = 7
    # brillo especular
    spec = np.hypot(xx - (cx - r * 0.42), yy - (cy - r * 0.45)) <= max(1.0, r * 0.16)
    idx[spec & inside] = 6
    # contorno
    edge = inside & (d > r - 1.1)
    idx[edge] = 1
    return idx

def save_indexed(idx, pal, path):
    img = Image.fromarray(idx, 'P')
    flat = [v for c in pal for v in c]
    img.putpalette(flat + [0] * (768 - len(flat)))
    img.save(path)

def save_jasc(pal, path):
    with open(path, 'w', newline='\r\n') as f:
        f.write('JASC-PAL\n0100\n16\n')
        for c in pal[:16]:
            f.write(f'{c[0]} {c[1]} {c[2]}\n')

os.makedirs(f'{ROOT}/graphics/items/icon_palettes', exist_ok=True)
# ícono compartido (24x24): orbe con pequeño reflejo, colores dados por la paleta
icon = orb_indices(24, 12, 12.5, 9.5)
save_indexed(icon, palette_for(COLORS['red']), f'{ROOT}/graphics/items/icons/sphere.png')
for name, base in COLORS.items():
    pal = palette_for(base)
    save_jasc(pal, f'{ROOT}/graphics/items/icon_palettes/{name}_sphere.pal')
    # sprite de excavación: orbe de 2x2 casillas (32x32) en lienzo 64x64
    big = np.zeros((64, 64), dtype=np.uint8)
    big[0:32, 0:32] = orb_indices(32, 16, 16, 15.2)
    save_indexed(big, pal, f'{ROOT}/graphics/mining_minigame/items/{name}_sphere.png')
print('ok')
