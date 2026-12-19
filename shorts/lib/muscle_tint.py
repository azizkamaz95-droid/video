#!/usr/bin/env python3
"""Colorie UN muscle précis sur un dessin d'encre (fond noir) : segmentation par « graines » + bassin versant (watershed)
qui s'arrête sur les traits d'encre. Les graines sont des points (x, y) en pixels de l'image d'origine.

usage (module) : from muscle_tint import tint
  tint("pose.png", "out.png", muscles=[{"seeds": [(110,285),(135,288)], "color": "#E13334"}], others=[(80,350),(130,318)])
- muscles : une ou plusieurs zones à colorier (une couleur chacune) ; others : points posés sur les AUTRES muscles/parties
  voisines (ce qui ne doit pas être coloré) pour que le remplissage s'arrête à la frontière du muscle.
Le short orange et le fond noir ne sont jamais colorés ; les traits d'encre restent noirs par-dessus la couleur."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi


def _rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def tint(src, out, muscles, others=(), line_thr=70, radius=3, strength=1.0, debug=None):
    im = Image.open(src).convert("RGB")
    a = np.array(im).astype(float)
    g = a.mean(axis=2)
    mx, mn = a.max(axis=2), a.min(axis=2)
    orange = ((mx - mn) > 60) & (a[..., 0] > a[..., 2] + 40)
    ink = g < line_thr
    elev = np.clip(255 - ndi.gaussian_filter(g, 0.8), 0, 255).astype(np.uint8)
    BG = 1
    markers = np.zeros(g.shape, np.int32)
    markers[ink | orange] = BG
    labels = {}
    nxt = 2
    for k, m in enumerate(muscles):
        labels[nxt] = m
        for (x, y) in m["seeds"]:
            yy, xx = np.ogrid[:g.shape[0], :g.shape[1]]
            markers[((xx - x) ** 2 + (yy - y) ** 2 <= radius ** 2)] = nxt
        nxt += 1
    OTH = nxt
    for (x, y) in others:
        yy, xx = np.ogrid[:g.shape[0], :g.shape[1]]
        markers[((xx - x) ** 2 + (yy - y) ** 2 <= radius ** 2)] = OTH
    lab = ndi.watershed_ift(elev, markers)
    res = a.copy()
    for L, m in labels.items():
        mk = (lab == L)
        if m.get('poly'):
            pm = Image.new('L', im.size, 0); ImageDraw.Draw(pm).polygon(m['poly'], fill=255)
            pm = np.array(pm) > 0
            dark = mx < 25
            lb, _ = ndi.label(dark)
            edge = set(np.unique(np.concatenate([lb[0], lb[-1], lb[:, 0], lb[:, -1]]))) - {0}
            bgmask = np.isin(lb, list(edge))
            mk = pm & ~bgmask & ~orange        # toute la peau (et l'encre) dans le contour du muscle, rien d'autre
        holes = ndi.binary_fill_holes(mk) & ~mk
        hl, hn = ndi.label(holes)
        if hn:
            sizes = ndi.sum(holes, hl, range(1, hn + 1))
            small = np.isin(hl, [i + 1 for i, z in enumerate(sizes) if z < 500])
            mk = mk | small           # on ne comble que les petits îlots (hachures) à l'intérieur du muscle
        mk = mk & ~orange
        mask = mk.astype(float)
        mask = ndi.gaussian_filter(mask, 1.4)[..., None] * m.get('strength', strength)
        col = np.array(_rgb(m["color"])) / 255.0
        res = res * (1 - mask) + (res * col) * mask
    Image.fromarray(res.clip(0, 255).astype("uint8")).save(out)
    if debug:
        Image.fromarray(((lab * 40) % 255).astype("uint8")).save(debug)
    return out
