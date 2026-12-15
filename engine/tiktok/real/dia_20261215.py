"""Producción 15/12/2026 — RETO 10.000, día 16 (martes). Todo 2D salvo la ciudad. Voz: core.VOICES (= supertonicR:5) en todo
(Hugging Face sigue con 403 del proxy: Chatterbox/F5/XTTS imposibles).
MEJORA DEL DÍA (motor v56): `moon_disc()` = Luna llena REAL (mapa NASA proyectado en ortográfica por numpy, con halo) para 2D y 3D
  (`SUPERMOON` en la ciudad); `magic_grid()` = truco de paridad interactivo con comprobación exhaustiva por código (assert);
  `bro()`/`parcel()` = dos cuñados que se lanzan un paquete que cambia de forma.
  5301 EXPLOTAR · NOTICIA ÚTIL CON PLAN: SUPERLUNA DE NOCHEBUENA. El Independiente 27/11/2026 y OKDiario: llena el 24/12 a las 02:28
       (península), 356.740 km, la más cercana de 2026, ~8 % más grande y ~16 % más brillante que una llena media. Cálculo propio (ephem):
       llenas en fecha 24/12 hora española: 2007 (02:15), 2026 (02:28), 2045 (01:48); 2015 y 2034 caen en 25/12. Salida en Madrid
       24/12 18:19, Barcelona 17:50, azimut ~54° (este-noreste); a las 21 h ~26° de altura, 99 % iluminada.
  5302 EXPLORAR · POV/STORYTIME DE CUÑADOS: los pantalones de Kunkel y Collette, 1964–1989 (Wikipedia 'Pesky Pants', Snopes, TIFO):
       1977 cemento, 1980 caja fuerte soldada, 1981 coche aplastado, 1983 cohete de 17,5 pies (5,3 m), 1989 vidrio fundido → cenizas en urna.
  5303 EXPLORAR · NOTICIA ANIMAL DE LA SEMANA: oxitocina de gatos y dueños (Euronews 13/12/2026; U. de Kioto, Saho Takagi, iScience nov. 2026;
       29 gatos, 19 dueños, orina, un mes, collar Bluetooth; correlación, no causa).
  5304 EXPLOTAR · TRUCO EN DIRECTO (carta que desaparece 12/12: 5 envíos y 8 comentarios): pon el dedo y adivino dónde acabas (paridad)."""
import math, sys, random, os
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, vgrad, stars, snow
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB18CFF; PINK = 0xFFFF7AB8


# ============================ motor v56
_MOON = None


def moon_image(n=900):
    """v56: cara visible de la Luna llena (mapa equirrectangular → ortográfica). También la exporta para la ciudad 3D."""
    global _MOON
    if _MOON is None:
        from PIL import Image
        m = np.asarray(Image.open("/home/claude/t3d/tex/moon_1024.jpg").convert("RGB")).astype(np.float32)
        h, w = m.shape[:2]
        y, x = np.mgrid[0:n, 0:n]; u = (x - n / 2 + .5) / (n / 2); v = -(y - n / 2 + .5) / (n / 2)
        r2 = u * u + v * v; z = np.sqrt(np.clip(1 - r2, 0, 1))
        lat = np.arcsin(np.clip(v, -1, 1)); lon = np.arctan2(u, z)
        from scipy.ndimage import map_coordinates
        co = [(0.5 - lat / np.pi) * (h - 1), (lon / (2 * np.pi) + .5) * (w - 1)]
        px = np.stack([map_coordinates(m[..., k], co, order=1, mode="wrap") for k in range(3)], -1)
        px = np.clip((px / 255 - .5) * 1.35 + .80, 0, 1) * np.array([255, 243, 208]) * (.80 + .20 * z[..., None])
        al = np.clip((1 - np.sqrt(r2)) * n / 4, 0, 1)
        rgba = np.dstack([px * al[..., None], al * 255]).clip(0, 255).astype(np.uint8)
        _MOON = skia.Image.fromarray(rgba, colorType=skia.kRGBA_8888_ColorType)
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "v3d/moon_disc.png")
        if not os.path.exists(out):
            Image.fromarray(np.dstack([px, al * 255]).clip(0, 255).astype(np.uint8), "RGBA").resize((512, 512)).save(out)
    return _MOON


def moon_disc(c, x, y, r, a=1.0, halo=1.0):
    K.glow(c, x, y, r * 2.3, 0xFFFFE9B8, .45 * a * halo)
    K.glow(c, x, y, r * 1.5, 0xFFFFF4D8, .45 * a * halo)
    p = skia.Paint(AntiAlias=True); p.setAlphaf(clamp(a))
    c.drawImageRect(moon_image(), skia.Rect(x - r, y - r, x + r, y + r), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), p)


def town(c, t, base=1640, col=0xFF070B18, lit=.5):
    for i in range(10):
        x = i * 116 - 30; hh = 120 + (i * 53 % 150)
        rect(c, x, base - hh, 112, H - base + hh, col, 4)
        tri = skia.Path(); tri.moveTo(x - 8, base - hh + 2); tri.lineTo(x + 56, base - hh - 60); tri.lineTo(x + 120, base - hh + 2); tri.close()
        c.drawPath(tri, fill(col)); c.drawPath(tri, stroke(0xAAE8F0FF, 5))
        for k in range(3):
            if random.Random(i * 9 + k).random() < lit + .25:
                f = .75 + .25 * math.sin(t * 2 + i + k)
                rect(c, x + 20 + (k % 2) * 44, base - hh + 26 + (k // 2) * 56, 30, 36, with_alpha(0xFFFFC870, f), 3)


def night(c, t):
    vgrad(c, 0xFF050A22, 0xFF23306A); stars(c, t, 110, 5, 1500, .9)


# ============================ 5301 SUPERLUNA DE NOCHEBUENA
def s_moon(c, t, P, V):
    sid, lt, d = seg(P, t)
    night(c, t)
    if sid == "h":
        moon_disc(c, W / 2, 1180 - 16 * lt, 345 + 10 * lt)
        town(c, t); snow(c, t, 60, 9, .7)
        rect(c, W / 2 - 300, 1590, 600, 130, 0xF0B3121F, 36)
        draw_text(c, "24 DICIEMBRE", W / 2, 1680, 70, WHITE, shadow=False)
        return
    if sid == "s1":
        moon_disc(c, W / 2, 900, 150 + 5 * math.sin(t * 2))
        for i, (yr, lab, col) in enumerate((("2007", "LA ÚLTIMA", WHITE), ("2026", "ESTA", GOLD), ("2045", "LA PRÓXIMA", CYAN))):
            k = ease_out(clamp((lt - (.2 + i * d * .3)) / .4))
            if k <= 0:
                continue
            y = 1200 + i * 195
            rect(c, 120 - 60 * (1 - k), y - 78, W - 240, 160, with_alpha(0xE0101A3C if i != 1 else 0xF04A3208, k), 34)
            draw_text(c, yr, 300, y + 34, 100, with_alpha(col, k), shadow=False)
            draw_text(c, lab, 720, y + 24, 58, with_alpha(WHITE, k), shadow=False)
        return
    if sid == "s2":
        k = ease_io(clamp(lt / (d * .6)))
        r0 = 200
        moon_disc(c, 290, 1130, r0, .85, .5)
        moon_disc(c, 740, 1130, r0 * lerp(1, 1.08, k), 1, lerp(.5, 1.25, k))
        draw_text(c, "NORMAL", 290, 1440, 52, WHITE, outline=8)
        draw_text(c, "NOCHEBUENA", 745, 1440, 56, GOLD, outline=8)
        rect(c, 120, 1510, W - 240, 170, with_alpha(0xE0101A3C, k), 34)
        draw_text(c, "8 % MÁS GRANDE", W / 2, 1582, 60, with_alpha(WHITE, k), shadow=False)
        draw_text(c, "16 % MÁS BRILLANTE", W / 2, 1654, 60, with_alpha(GOLD, k), shadow=False)
        return
    if sid == "s3":
        # ventana desde el salón: la Luna sube por el este
        k = clamp(lt / max(1, d))
        moon_disc(c, lerp(380, 560, k), lerp(1460, 980, k), 170)
        town(c, t, 1560)
        wall = 0xFF3A1E18
        for q in ((0, 720, 150, H - 720), (W - 150, 720, 150, H - 720), (0, 700, W, 60), (0, 1600, W, H - 1600)):
            rect(c, *q, wall)
        rect(c, 150, 1600, W - 300, 26, 0xFFE8D8C0); rect(c, W / 2 - 9, 760, 18, 840, 0xFFE8D8C0); rect(c, 150, 760, W - 300, 16, 0xFFE8D8C0)
        for i in range(13):
            x = 60 + i * 80; K.glow(c, x, 770 + 22 * math.sin(i * 1.3), 40, (RED, GOLD, GREEN, CYAN)[i % 4], .5 + .4 * math.sin(t * 5 + i))
            c.drawCircle(x, 770 + 22 * math.sin(i * 1.3), 11, fill((RED, GOLD, GREEN, CYAN)[i % 4]))
        rect(c, W / 2 - 360, 1660, 720, 120, 0xF0000000, 34)
        draw_text(c, "AL ANOCHECER · AL ESTE", W / 2, 1738, 52, GOLD, shadow=False)
        return
    if sid == "s4":
        moon_disc(c, W / 2, 1010, 210)
        town(c, t, 1640)
        for x, em in ((200, "👵"), (W - 200, "🧑")):
            p = skia.Paint(AntiAlias=True, Color=with_alpha(0xFFFFF1C8, .5 + .3 * math.sin(t * 4)), StrokeWidth=6, PathEffect=skia.DashPathEffect.Make([18, 18], -t * 60))
            c.drawLine(x, 1400, W / 2, 1010 + 215, p)
            c.drawCircle(x, 1480, 112, fill(0xFF15224E)); c.drawCircle(x, 1480, 112, stroke(GOLD, 6))
            K.emoji(c, em, x, 1480, 150)
        return
    moon_disc(c, W / 2, 900, 150)
    town(c, t, 1720); snow(c, t, 60, 9, .7)


V5301 = dict(slug="5301_superluna_nochebuena", accent=GOLD, drone=0.02, scene=s_moon, mood="luz", music=0.04, voices=K.VOICES,
             send="A QUIEN NO ESTARÁ EN TU MESA", dare=("s3", "GUÁRDATELO PARA EL 24", 1840), rehook=("s3", "APUNTA EL PLAN"),
             sfx=[("h", .2, "bell", .14), ("s1", .2, "click", .15)], segs=[
    dict(id="h", who="nar", say="Esta Nochebuena pasará algo en el cielo que no se repite hasta dos mil cuarenta y cinco.",
         cap="No se repite hasta *2045*", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="Habrá luna llena justo el veinticuatro de diciembre, y eso no pasaba desde el año dos mil siete.",
         cap="Luna llena *EN NOCHEBUENA*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Y además es una superluna: la luna llena más cercana de todo el año.",
         cap="La *MÁS CERCANA* del año", hold=0.3),
    dict(id="s3", who="nar", cut=True, say="Antes de cenar, asómate a la ventana, mira hacia el este, y la verás subir.",
         cap="Asómate *ANTES DE CENAR*", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Y aunque tu familia cene en otra ciudad, estaréis mirando la misma luna.",
         cap="Lejos, pero con | *LA MISMA LUNA*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien no vas a tener en la mesa, y sígueme, porque el día veintitrés te aviso de la hora.",
         cap="Mándaselo a quien | *ECHARÁS DE MENOS*"),
])


def ov_moon(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s2" and lt > .8:
        K.tag(c, W / 2, 1840, "EL INDEPENDIENTE · LLENA 24/12, 02:28 H", lt - .8, accent=WHITE, size=28)
    if sid == "s1" and lt > 1.2:
        K.tag(c, W / 2, 1840, "LUNA LLENA EN 24/12, HORA ESPAÑOLA", lt - 1.2, accent=WHITE, size=28)


# ============================ 5302 LA GUERRA DE LOS CUÑADOS
def pants(c, x, y, s, rot=0.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    p = skia.Path(); p.moveTo(-62, -100); p.lineTo(62, -100); p.lineTo(84, 110); p.lineTo(18, 110); p.lineTo(0, -20); p.lineTo(-18, 110); p.lineTo(-84, 110); p.close()
    c.drawPath(p, fill(with_alpha(0xFFB08A3E, a))); c.drawPath(p, stroke(with_alpha(0xFF3A2810, a), 7))
    rect(c, -64, -104, 128, 24, with_alpha(0xFF5A3A18, a), 5); rect(c, -12, -106, 24, 28, with_alpha(GOLD, a), 4)
    for q in (-50, 40):
        c.drawCircle(q, 20 + q * .4, 11, fill(with_alpha(0xFF7FA04A, a)))
    c.restore()


def parcel(c, kind, x, y, s, rot, t):
    """v56: el mismo regalo con envoltorio cada vez más bestia."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if kind == "pants":
        pants(c, 0, 0, 1.0)
    elif kind == "gift":
        K.emoji(c, "🎁", 0, 0, 240)
    elif kind == "concrete":
        rect(c, -125, -115, 250, 230, 0xFF8F959C, 12); rect(c, -125, -115, 250, 34, 0xFFB5BBC2, 12)
        for i in range(22):
            q = random.Random(i); c.drawCircle(q.uniform(-110, 110), q.uniform(-70, 105), q.uniform(3, 9), fill(0xFF6C7178))
        rect(c, -18, -115, 36, 230, RED); rect(c, -125, -18, 250, 36, RED)
    elif kind == "safe":
        rect(c, -130, -130, 260, 260, 0xFF3E4A5C, 22); rect(c, -104, -104, 208, 208, 0xFF56657C, 14)
        c.drawCircle(0, 0, 58, fill(0xFF222B38)); c.drawCircle(0, 0, 58, stroke(0xFFD5DEE9, 8))
        for i in range(3):
            an = t * 2 + i * math.pi / 3 * 2; c.drawLine(0, 0, math.cos(an) * 52, math.sin(an) * 52, stroke(0xFFD5DEE9, 10))
    elif kind == "car":
        rect(c, -150, -120, 300, 240, 0xFF2F8F5B, 26)
        for i in range(7):
            q = random.Random(i + 40); x0 = q.uniform(-140, 60); y0 = q.uniform(-110, 90)
            p = skia.Path(); p.moveTo(x0, y0); p.lineTo(x0 + q.uniform(50, 90), y0 + q.uniform(-30, 30)); p.lineTo(x0 + q.uniform(10, 50), y0 + q.uniform(20, 60)); p.close()
            c.drawPath(p, fill((0xFF236E46, 0xFF49B57A, 0xFF1A5536)[i % 3]))
        c.drawCircle(-105, 40, 44, fill(0xFF16181C)); c.drawCircle(-105, 40, 18, fill(0xFFB9C0C8)); c.drawCircle(95, -55, 26, fill(0xFFFFF2B0)); rect(c, 30, 70, 110, 22, 0xFFCFD6DE, 8)
    elif kind == "rocket":
        K.glow(c, 0, 330, 130 + 30 * math.sin(t * 30), 0xFFFF8A2A, .9)
        fl = skia.Path(); fl.moveTo(-60, 260); fl.lineTo(0, 400 + 40 * math.sin(t * 40)); fl.lineTo(60, 260); fl.close(); c.drawPath(fl, fill(GOLD))
        p = skia.Path(); p.moveTo(0, -330); p.cubicTo(120, -200, 110, 60, 90, 260); p.lineTo(-90, 260); p.cubicTo(-110, 60, -120, -200, 0, -330); p.close()
        c.drawPath(p, fill(0xFFE9EEF4)); c.drawPath(p, stroke(0xFF38445A, 8))
        for sx in (-1, 1):
            f = skia.Path(); f.moveTo(sx * 88, 120); f.lineTo(sx * 180, 290); f.lineTo(sx * 88, 250); f.close(); c.drawPath(f, fill(RED))
        c.drawCircle(0, -60, 72, fill(0xFF20304E)); pants(c, 0, -58, .46, 6 * math.sin(t * 3)); c.drawCircle(0, -60, 72, stroke(0xFF38445A, 12))
    elif kind == "urn":
        p = skia.Path(); p.moveTo(-60, -120); p.lineTo(60, -120); p.cubicTo(160, -40, 130, 90, 60, 130); p.lineTo(-60, 130); p.cubicTo(-130, 90, -160, -40, -60, -120); p.close()
        c.drawPath(p, fill(0xFFC9922E)); c.drawPath(p, stroke(0xFF6B4710, 8)); rect(c, -78, -146, 156, 34, 0xFFE9BC5A, 12); c.drawCircle(0, -164, 20, fill(0xFFE9BC5A))
        pants(c, 0, 10, .42, 0, .75)
    c.restore()


def bro(c, x, y, s, col, t, face="ok", arm=0.0, flip=1, name=None):
    """v56: cuñado de jersey navideño. arm 0–1 = brazos arriba. face: ok | shock | evil."""
    c.save(); c.translate(x, y); c.scale(s * flip, s)
    for sx in (-34, 34):
        c.drawLine(sx, 150, sx, 270, stroke(0xFF26324A, 40)); rect(c, sx - 26, 258, 62, 26, 0xFF15181F, 10)
    rect(c, -82, -10, 164, 190, col, 46); rect(c, -82, 60, 164, 26, WHITE, 0)
    for i in range(5):
        c.drawCircle(-60 + i * 30, 73, 8, fill(RED))
    for sx in (-1, 1):
        an = lerp(1.2, -1.0, arm); ex, ey = sx * (80 + 85 * math.cos(an)), 30 + 100 * math.sin(an)
        c.drawLine(sx * 70, 25, ex, ey, stroke(col, 36)); c.drawCircle(ex, ey, 23, fill(0xFFF2C49B))
    hy = -90 + 5 * math.sin(t * 6)
    c.drawCircle(0, hy, 82, fill(0xFFF2C49B))
    hp = skia.Path(); hp.addArc(skia.Rect(-84, hy - 86, 84, hy + 82), 180, 180); hp.close(); c.drawPath(hp, fill(0xFF5A3A22 if col == 0xFF2E7BD6 else 0xFF2B2320))
    for sx in (-28, 28):
        c.drawCircle(sx, hy + 8, 17 if face == "shock" else 12, fill(WHITE)); c.drawCircle(sx + 3, hy + 9, 7, fill(INK))
        if face == "evil":
            c.drawLine(sx - 20, hy - (18 if sx < 0 else 2), sx + 20, hy - (2 if sx < 0 else 18), stroke(INK, 8))
    if face == "shock":
        c.drawOval(skia.Rect(-15, hy + 32, 15, hy + 66), fill(0xFF7A1F1F))
    else:
        mp = skia.Path(); mp.addArc(skia.Rect(-32, hy + 14, 32, hy + 56), 15, 150); c.drawPath(mp, stroke(INK, 8))
    c.restore()
    if name:
        draw_text(c, name, x, y + 345 * s, 50, WHITE, outline=8)


def room(c, t, hot=0.0):
    vgrad(c, K.lerp_color(0xFF5A1F2A, 0xFFB5320F, hot) if hasattr(K, "lerp_color") else 0xFF5A1F2A, 0xFF1E0C14)
    for i in range(12):
        rect(c, i * 92, 700, 46, 900, 0x14FFFFFF)
    rect(c, 0, 1600, W, 320, 0xFF3B2416); rect(c, 0, 1600, W, 12, 0xFF6A4328)
    for i in range(14):
        x = 20 + i * 80; y = 735 + 24 * math.sin(i * 1.2)
        c.drawCircle(x, y, 13, fill(with_alpha((RED, GOLD, GREEN, CYAN)[i % 4], .55 + .45 * math.sin(t * 5 + i * 2))))


def toss(u):
    """posición del paquete en vuelo: 0 = izquierda, 1 = derecha."""
    return lerp(330, W - 330, u), 1290 - 330 * math.sin(math.pi * u)


BIG = [("concrete", "1977", "CEMENTO"), ("safe", "1980", "CAJA FUERTE"), ("car", "1981", "COCHE APLASTADO")]


def s_bro(c, t, P, V):
    sid, lt, d = seg(P, t)
    room(c, t, 0)
    BL, GR = 0xFF2E7BD6, 0xFF2F9E5A
    if sid in ("h", "s1", "s2"):
        per = {"h": 1.5, "s1": 99, "s2": .95}[sid]
        if sid == "s1":
            u = ease_io(clamp((lt - d * .62) / .8)); n = 0
        else:
            n = int(lt / per); u = ease_io(clamp((lt % per) / (per * .8)))
            if n % 2:
                u = 1 - u
        x, y = toss(u)
        bro(c, 235, 1330, .92, BL, t, "evil" if u > .5 else "shock" if sid != "s1" else "ok", 1 - u, 1, "LARRY")
        bro(c, W - 235, 1330, .92, GR, t + 1, "shock" if u > .5 else "evil", u, -1, "ROY")
        parcel(c, "gift" if sid == "s2" else "pants", x, y - 20, 1.15 if sid != "s2" else .95, 360 * u if sid == "s2" else 20 * math.sin(t * 4), t)
        if sid == "h":
            rect(c, 70, 790, W - 140, 200, 0xF0B3121F, 34); draw_text(c, "+20 AÑOS REGALÁNDOSE", W / 2, 872, 62, WHITE, shadow=False); draw_text(c, "LOS MISMOS PANTALONES", W / 2, 954, 62, GOLD, shadow=False)
        if sid == "s1":
            rect(c, W / 2 - 170, 800, 340, 130, 0xE0000000, 30); draw_text(c, "1964", W / 2, 900, 100, GOLD, shadow=False)
        if sid == "s2":
            yr = int(lerp(1965, 1972, clamp(lt / d)) + .5)
            rect(c, W / 2 - 170, 760, 340, 130, 0xE0000000, 30); draw_text(c, str(yr), W / 2, 860, 100, GOLD, shadow=False)
        return
    if sid == "s3":
        i = min(2, int(lt / (d / 3))); l2 = lt - i * d / 3; k, yr, lab = BIG[i]
        y = lerp(500, 1230, clamp(l2 / .28) ** 2); sh = 14 * math.exp(-max(0, l2 - .28) * 9) * math.sin(l2 * 70)
        c.save(); c.translate(0, sh)
        sq = 1 + .16 * math.exp(-max(0, l2 - .28) * 8) * math.cos(l2 * 30) * (l2 > .28)
        for q in range(10):
            pu = clamp((l2 - .28) / .6)
            if 0 < pu < 1:
                an = math.pi * q / 9; c.drawCircle(W / 2 - math.cos(an) * (150 + 260 * pu), 1480 - math.sin(an) * 60 * pu, 46 * (1 - pu), fill(with_alpha(0xFFD9C7B0, .6 * (1 - pu))))
        parcel(c, k, W / 2, y, 1.85 * sq, 3 * math.sin(t * 3), t)
        c.restore()
        rect(c, 110, 1610, W - 220, 170, 0xF0000000, 36)
        draw_text(c, yr, 250, 1722, 84, GOLD, shadow=False); draw_text(c, lab, 665, 1714, 50, WHITE, shadow=False)
        return
    if sid == "s4":
        vgrad(c, 0xFF0B1440, 0xFF3A4F9A); stars(c, t, 80, 4, 1500)
        parcel(c, "rocket", W / 2 + 8 * math.sin(t * 40), 1190 - 10 * lt, 1.05, 4 * math.sin(t * 2), t)
        for i in range(9):
            q = (t * 1.5 + i / 9) % 1
            c.drawCircle(W / 2 + ((i * 4) % 9 - 4) * 85 * q, 1620 + 130 * q, 60 + 50 * q, fill(with_alpha(0xFFE8E0D8, .5 * (1 - q))))
        rect(c, 70, 1660, 300, 130, 0xF0000000, 30); draw_text(c, "1983", 220, 1755, 90, GOLD, shadow=False)
        c.drawLine(890, 860, 890, 1500, stroke(WHITE, 8)); c.drawLine(860, 860, 920, 860, stroke(WHITE, 8)); c.drawLine(860, 1500, 920, 1500, stroke(WHITE, 8))
        draw_text(c, "5 m", 975, 1195, 66, WHITE, outline=8)
        return
    if sid == "s5":
        half = d * .52
        if lt < half:
            K.glow(c, W / 2, 1250, 620, 0xFFFF6A1A, .7 + .2 * math.sin(t * 20))
            pants(c, W / 2, 1180, 2.0, 5 * math.sin(t * 9), 1 - .7 * clamp(lt / half))
            for i in range(8):
                K.emoji(c, "🔥", 190 + i * 100, 1480 - 60 * abs(math.sin(t * 6 + i)), 190)
        else:
            k = ease_out(clamp((lt - half) / .5))
            K.glow(c, W / 2, 1200, 480, GOLD, .4)
            parcel(c, "urn", W / 2, lerp(900, 1200, k), 1.7, 0, t)
            for i in range(14):
                q = (t * .4 + i / 14) % 1; c.drawCircle(W / 2 + 130 * math.sin(i * 2 + t), 950 - 180 * q, 7, fill(with_alpha(0xFFBBBBBB, .7 * (1 - q))))
        rect(c, W / 2 - 170, 1650, 340, 130, 0xF0000000, 30); draw_text(c, "1989", W / 2, 1748, 96, GOLD, shadow=False)
        return
    bro(c, 200, 1600, .75, BL, t, "evil", .9, 1); bro(c, W - 200, 1600, .75, GR, t + 1, "shock", .2, -1)
    parcel(c, "gift", W / 2, 900 + 30 * math.sin(t * 5), 1.0, 10 * math.sin(t * 4), t)


V5302 = dict(slug="5302_guerra_de_cunados", accent=GOLD, drone=0.02, scene=s_bro, mood="epico", music=0.045, voices=K.VOICES,
             send="A TU CUÑADO", dare=("s2", "ESTO ES PARA TU CUÑADO", 1840), rehook=("s4", "Y LUEGO, EL COHETE"), reveal=("s5", "EL FINAL"),
             sfx=[("s3", .28, "click", .3), ("s4", .1, "bell", .12)], segs=[
    dict(id="h", who="nar", say="Dos cuñados pasaron más de veinte años regalándose los mismos pantalones horribles.",
         cap="Guerra de *CUÑADOS*", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="Historia real: a Larry no le gustaban, y se los regaló a su cuñado Roy.",
         cap="Historia *REAL*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Roy se los devolvió por Navidad, y así, un año tras otro.",
         cap="Y otra vez, | *AÑO TRAS AÑO*", hold=0.2),
    dict(id="s3", who="nar", cut=True, say="Hasta que se picaron, y los metieron en cemento, en una caja fuerte, y en un coche aplastado.",
         cap="Y se *PICARON*", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Un año llegaron dentro de un cohete de cinco metros, relleno de cemento.",
         cap="Un *COHETE* de 5 metros", hold=0.3),
    dict(id="s5", who="nar", cut=True, say="Al final, intentando meterlos en cristal fundido, ardieron. Y el último regalo fue una urna con las cenizas.",
         cap="El último regalo: | *LAS CENIZAS*", hold=0.4),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a tu cuñado, para que vaya sabiendo lo que le espera.",
         cap="Mándaselo a | *TU CUÑADO*"),
])


def ov_bro(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s1" and lt > .8:
        K.tag(c, W / 2, 1840, "LARRY KUNKEL Y ROY COLLETTE · EE. UU., 1964–1989", lt - .8, accent=WHITE, size=28)


# ============================ 5303 TU GATO Y TÚ
def cat(c, x, y, s, t, happy=1.0, col=0xFFF2994A, walk=0.0):
    """v56: gato sentado de frente, cola que se mueve, parpadeo lento."""
    dk = 0xFFC86F24
    c.save(); c.translate(x, y); c.scale(s, s)
    tl = skia.Path(); sw = 50 * math.sin(t * 2.2); tl.moveTo(95, 190); tl.cubicTo(230, 190, 170 + sw, 60, 235 + sw, -20); c.drawPath(tl, skia.Paint(AntiAlias=True, Color=dk, Style=skia.Paint.kStroke_Style, StrokeWidth=38, StrokeCap=skia.Paint.kRound_Cap))
    c.drawOval(skia.Rect(-130, -10, 130, 230), fill(col)); c.drawOval(skia.Rect(-70, 50, 70, 225), fill(0xFFFFE9D0))
    for sx in (-48, 48):
        c.drawOval(skia.Rect(sx - 38, 185, sx + 38, 240), fill(0xFFFFE9D0))
    hy = -90 + 4 * math.sin(t * 2)
    for sx in (-1, 1):
        e = skia.Path(); e.moveTo(sx * 115, hy - 30); e.lineTo(sx * 98, hy - 150); e.lineTo(sx * 25, hy - 92); e.close(); c.drawPath(e, fill(col))
        e = skia.Path(); e.moveTo(sx * 98, hy - 52); e.lineTo(sx * 90, hy - 118); e.lineTo(sx * 48, hy - 84); e.close(); c.drawPath(e, fill(PINK))
    c.drawOval(skia.Rect(-128, hy - 105, 128, hy + 95), fill(col))
    for i in (-1, 0, 1):
        c.drawLine(i * 26, hy - 98, i * 20, hy - 58, stroke(dk, 12))
    c.drawOval(skia.Rect(-58, hy + 12, 58, hy + 84), fill(0xFFFFE9D0))
    bl = (t % 2.6) > 2.2
    for sx in (-52, 52):
        if bl:
            a = skia.Path(); a.addArc(skia.Rect(sx - 26, hy - 22, sx + 26, hy + 18), 20, 140); c.drawPath(a, stroke(INK, 8))
        else:
            c.drawOval(skia.Rect(sx - 26, hy - 34, sx + 26, hy + 22), fill(0xFFB8F26A)); c.drawOval(skia.Rect(sx - 9, hy - 30, sx + 9, hy + 18), fill(INK)); c.drawCircle(sx + 6, hy - 16, 6, fill(WHITE))
    n = skia.Path(); n.moveTo(-13, hy + 24); n.lineTo(13, hy + 24); n.lineTo(0, hy + 40); n.close(); c.drawPath(n, fill(0xFFE0567A))
    for sx in (-1, 1):
        a = skia.Path(); a.addArc(skia.Rect(min(0, sx * 30), hy + 28, max(0, sx * 30), hy + 60), 10, 160); c.drawPath(a, stroke(INK, 6))
        for k in (-1, 1):
            c.drawLine(sx * 62, hy + 40 + k * 8, sx * 150, hy + 32 + k * 22, stroke(0xCCFFFFFF, 4))
    c.restore()


def human(c, x, y, s, t, stress=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -120, 20, 240, 230, 0xFF7C5CE0, 70)
    c.drawCircle(0, -80, 108, fill(0xFFF2C49B))
    p = skia.Path(); p.addArc(skia.Rect(-114, -194, 114, 34), 172, 196); p.close(); c.drawPath(p, fill(0xFF4A2A1C))
    for sx in (-1, 1):
        c.drawOval(skia.Rect(sx * 100 - 24, -140, sx * 100 + 24, 40), fill(0xFF4A2A1C))
        c.drawCircle(sx * 38, -72, 12, fill(INK)); c.drawCircle(sx * 64, -38, 18, fill(0x66FF6A8A))
    m = skia.Path(); m.addArc(skia.Rect(-34, -62, 34, -12), 15, 150); c.drawPath(m, stroke(INK, 8))
    c.restore()


def tube(c, x, y, h, k, col, t, label=None, w=110):
    rect(c, x - w / 2 - 8, y - 8, w + 16, h + 16, 0xFFDCE6F2, 60); rect(c, x - w / 2, y, w, h, 0xFF121A30, 52)
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y, w, h), 52, 52), True)
    ly = y + h * (1 - clamp(k)); p = skia.Path(); p.moveTo(x - w / 2, y + h)
    for i in range(12):
        p.lineTo(x - w / 2 + i * w / 11, ly + 7 * math.sin(i * .9 + t * 5))
    p.lineTo(x + w / 2, y + h); p.close(); c.drawPath(p, fill(col))
    for i in range(6):
        q = (t * .5 + i / 6) % 1; c.drawCircle(x + 28 * math.sin(i * 2.1 + t), lerp(y + h, ly, q), 6, fill(0x88FFFFFF))
    c.restore()
    if label:
        draw_text(c, label, x, y + h + 62, 42, WHITE, outline=8)


def hearts(c, t, x0, x1, y, n=6):
    for i in range(n):
        q = (t * .45 + i / n) % 1
        K.emoji(c, "❤", lerp(x0, x1, q), y - 130 * math.sin(math.pi * q), 60 * math.sin(math.pi * q) + 14)


def s_cat(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF2A1A5A, 0xFF0D0A26)
    for i in range(16):
        q = random.Random(i); c.drawCircle(q.uniform(0, W), (q.uniform(700, H) - t * 25) % 1220 + 700, q.uniform(8, 26), fill(0x18FFFFFF))
    if sid == "h":
        cat(c, W / 2, 1260, 1.75 + .02 * math.sin(t * 3), t)
        K.emoji(c, "❓", 190, 960 + 18 * math.sin(t * 4), 150); K.emoji(c, "❤", W - 190, 960 + 18 * math.cos(t * 4), 150)
        return
    if sid == "s1":
        cat(c, 290, 1180, .85, t); human(c, W - 290, 1180, .85, t)
        for x, v, lab in ((290, 29, "GATOS"), (W - 290, 19, "DUEÑOS")):
            k = ease_out(clamp(lt / 1.6)); rect(c, x - 185, 1440, 370, 200, 0xE0101A3C, 34)
            draw_text(c, str(int(round(v * k))), x, 1550, 110, GOLD, shadow=False); draw_text(c, lab, x, 1615, 48, WHITE, shadow=False)
        K.emoji(c, "🧪", W / 2, 1180 + 14 * math.sin(t * 4), 150, rot=14 * math.sin(t * 5))
        return
    if sid in ("s2", "s3"):
        cat(c, 230, 1560, .68, t); human(c, W - 230, 1560, .68, t)
        k = .28 + .55 * ease_io(clamp((lt - .5) / (d * .6)))
        if sid == "s2":
            tube(c, 230, 860, 430, k, PINK, t); tube(c, W - 230, 860, 430, k, PINK, t)
            hearts(c, t, 320, W - 320, 1120)
            draw_text(c, "OXITOCINA", W / 2, 800, 60, PINK, outline=10)
        else:
            tube(c, 230, 860, 430, k, PINK, t); tube(c, W - 230, 860, 430, 1.05 - k, 0xFFFFA23A, t)
            draw_text(c, "OXITOCINA", 250, 805, 48, PINK, outline=8); draw_text(c, "ESTRÉS", W - 230, 805, 52, 0xFFFFA23A, outline=8)
            draw_text(c, "▲", 400, 1120 - 14 * math.sin(t * 6), 100, GREEN, outline=8); draw_text(c, "▼", W - 400, 1120 + 14 * math.sin(t * 6), 100, CYAN, outline=8)
        return
    if sid == "s4":
        k = ease_io(clamp((lt - .3) / (d * .7)))
        rect(c, 0, 1560, W, 360, 0xFF1C1440)
        human(c, W - 300, 1350, .95, t); cat(c, lerp(170, 520, k), 1390 - 12 * abs(math.sin(lt * 9)) * (k < .98), .8, t)
        if k > .7:
            hearts(c, t, 480, 800, 1040, 5)
        rect(c, 140, 1650, W - 280, 130, 0xF0000000, 34)
        draw_text(c, "TIEMPO CERCA > AÑOS JUNTOS", W / 2, 1735, 48, GOLD, shadow=False)
        return
    if sid == "s5":
        cat(c, W / 2, 1180, 1.25, t)
        rect(c, 130, 1530, W - 260, 230, 0xF0101A3C, 36)
        draw_text(c, "POCOS GATOS", W / 2, 1620, 64, WHITE, shadow=False); draw_text(c, "ES UNA PISTA, NO UNA PRUEBA", W / 2, 1705, 44, GOLD, shadow=False)
        return
    cat(c, W / 2, 930, .75, t)


V5303 = dict(slug="5303_tu_gato_y_tu", accent=PINK, drone=0.02, scene=s_cat, mood="luz", music=0.04, voices=K.VOICES,
             send="A QUIEN VIVE CON UN GATO", dare=("s2", "MÁNDASELO A QUIEN TIENE GATO", 1840), rehook=("s3", "Y HAY MÁS"),
             sfx=[("s2", .5, "bubble", .2), ("s3", .5, "bubble", .2)], segs=[
    dict(id="h", who="nar", say="¿Tu gato te quiere? Unos científicos han buscado la respuesta en su pis.",
         cap="¿Tu *GATO* te quiere?", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="En la Universidad de Kioto midieron las hormonas de veintinueve gatos y de sus dueños.",
         cap="Midieron sus *HORMONAS*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Cuanta más hormona del cariño tenía el dueño, más solía tener su gato.",
         cap="Las dos *SUBEN A LA VEZ*", hold=0.3),
    dict(id="s3", who="nar", cut=True, say="Y cuando el gato tenía más, su humano solía tener menos hormona del estrés.",
         cap="Más en el gato, | *MENOS ESTRÉS* en ti", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Y pesaba más el tiempo que pasaban cerca, que los años juntos.",
         cap="Cuenta el tiempo | que pasáis *CERCA*", hold=0.3),
    dict(id="s5", who="nar", cut=True, say="Ojo, son pocos gatos: es una pista, y no una prueba.",
         cap="Es una *PISTA*", hold=0.2),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien vive con un gato, y comenta cómo se llama el tuyo.",
         cap="Comenta cómo | *SE LLAMA* tu gato"),
])


def ov_cat(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s1" and lt > .6:
        K.tag(c, W / 2, 1840, "U. DE KIOTO · iSCIENCE 2026 · EURONEWS 13/12", lt - .6, accent=WHITE, size=28)


# ============================ 5304 PON EL DEDO
GRID = [("🦌", "RENO"), ("🎄", "ÁRBOL"), ("🎁", "REGALO"), ("🧸", "OSITO"), ("🕯", "VELA"), ("🍬", "DULCE"), ("🚂", "TREN"), ("👼", "ÁNGEL"), ("🌙", "LUNA")]
REMOVE = [("s3", {1, 7}, 3), ("s4", {0, 2, 8}, 1), ("s5", {5}, 1)]
FINAL = 3


def _verify():
    """recorre TODOS los caminos posibles: nadie está nunca en una casilla retirada y todos acaban en FINAL."""
    nb = lambda i, al: {j for j in al if abs(j % 3 - i % 3) + abs(j // 3 - i // 3) == 1}
    al = set(range(9)); S = set()
    for i in al:
        s = {i}
        for _ in GRID[i][1]:
            s = set().union(*[nb(j, al) for j in s])
        S |= s
    for _, rem, k in REMOVE:
        assert not rem & S; al -= rem
        for _ in range(k):
            assert all(nb(j, al) for j in S); S = set().union(*[nb(j, al) for j in S])
    assert S == {FINAL}


_verify()


def magic_grid(c, t, gone, going=None, gk=0.0, hot=None, hk=0.0, x0=90, y0=760, cs=300, names=True):
    for i, (em, nm) in enumerate(GRID):
        x, y = x0 + cs * (i % 3 + .5), y0 + cs * (i // 3 + .5)
        if i in gone:
            c.drawRoundRect(skia.Rect(x - 130, y - 130, x + 130, y + 130), 34, 34, stroke(0x22FFFFFF, 5)); continue
        k = 1.0; rot = 0
        if going and i in going:
            k = 1 - ease_io(clamp(gk)); rot = 180 * (1 - k)
            if 0 < gk < 1:
                for q in range(8):
                    an = q / 8 * 6.283; c.drawCircle(x + math.cos(an) * 170 * gk, y + math.sin(an) * 170 * gk, 12 * (1 - gk), fill(GOLD))
            if k < .02:
                continue
        is_hot = hot == i
        s = k * (1 + (.12 * hk * (1 + .3 * math.sin(t * 8)) if is_hot else 0))
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
        if is_hot:
            K.glow(c, 0, 0, 260, GOLD, .8 * hk)
        rect(c, -130, -130, 260, 260, 0xFF2C2160 if not is_hot else K_mix(0xFF2C2160, 0xFF8A5A00, hk), 34)
        c.drawRoundRect(skia.Rect(-130, -130, 130, 130), 34, 34, stroke(GOLD if is_hot else 0xFF7C6AE0, 6))
        K.emoji(c, em, 0, -28 + 4 * math.sin(t * 2.4 + i), 150)
        if names:
            draw_text(c, nm, 0, 108, 46, WHITE, shadow=False)
        c.restore()


def K_mix(a, b, k):
    f = lambda s: int(lerp((a >> s) & 255, (b >> s) & 255, clamp(k)))
    return 0xFF000000 | f(16) << 16 | f(8) << 8 | f(0)


def moves(c, n, lt, t0, y=1745, gap=.75):
    """puntos de pasos: n círculos que se rellenan al ritmo de la espera."""
    for i in range(n):
        x = W / 2 + (i - (n - 1) / 2) * 120; on = clamp((lt - t0 - i * gap) / .2)
        c.drawCircle(x, y, 44, fill(0xE0101020)); c.drawCircle(x, y, 44, stroke(CYAN, 6)); c.drawCircle(x, y, 36 * on, fill(CYAN))
        draw_text(c, str(i + 1), x, y + 17, 48, INK if on > .5 else WHITE, shadow=False)


def s_magic(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF1A0F3E, 0xFF070414); stars(c, t, 70, 8, 1900, .5)
    if sid == "h":
        magic_grid(c, t, set())
        an = t * 1.5; x, y = W / 2 + 300 * math.cos(an), 1210 + 300 * math.sin(an)
        K.glow(c, x, y, 150, CYAN, .8); K.emoji(c, "👆", x, y + 70, 220)
        return
    if sid == "s1":
        magic_grid(c, t, set()); return
    if sid == "s2":
        magic_grid(c, t, set())
        rect(c, 90, 1680, W - 180, 120, 0xF0101020, 34)
        draw_text(c, "RENO = 4 PASOS · ÁRBOL = 5", W / 2, 1758, 48, CYAN, shadow=False)
        return
    gone = set()
    for s, rem, k in REMOVE:
        if s == sid:
            magic_grid(c, t, gone, rem, (lt - .5) / .7)
            hold = next(g["hold"] for g in V["segs"] if g["id"] == s)
            moves(c, k, lt, max(.8, d - hold), gap=hold / max(1, k) * .85)
            return
        gone |= rem
    if sid == "s6":
        k = ease_out(clamp((lt - .5) / .5))
        magic_grid(c, t, gone, {4, 6}, (lt - .3) / .6, FINAL, k)
        return
    K.glow(c, W / 2, 900, 330, GOLD, .7); K.emoji(c, "🧸", W / 2, 900 + 12 * math.sin(t * 5), 270, rot=8 * math.sin(t * 3))


V5304 = dict(slug="5304_pon_el_dedo", accent=CYAN, drone=0.02, scene=s_magic, mood="misterio", music=0.035, voices=K.VOICES,
             send="A QUIEN NO CREE EN LA MAGIA", rehook=None, sfx=[
                 ("s3", .5, "bubble", .2), ("s4", .5, "bubble", .2), ("s5", .5, "bubble", .2), ("s6", .5, "bell", .22)], segs=[
    dict(id="h", who="nar", say="Pon el dedo en la pantalla, que te voy a leer la mente.", cap="Pon el *DEDO* aquí", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="Elige un dibujo cualquiera y ponlo encima.", cap="Elige *UNO*", hold=0.7),
    dict(id="s2", who="nar", cut=True, say="Muévete tantas casillas como letras tiene su nombre. Arriba, abajo o a los lados, sin diagonales.",
         cap="Una casilla | por cada *LETRA*", hold=2.6),
    dict(id="s3", who="nar", cut=True, say="No estás en el árbol ni en el ángel, así que fuera. Ahora muévete tres casillas.", cap="Muévete *3*", hold=1.8),
    dict(id="s4", who="nar", cut=True, say="En estas tres, tampoco estás. Mueve el dedo una casilla.", cap="Muévete *1*", hold=0.9),
    dict(id="s5", who="nar", cut=True, say="Y en el dulce, tampoco. Mueve el dedo una última vez.", cap="La *ÚLTIMA*", hold=0.9),
    dict(id="s6", who="nar", cut=True, say="Y ahora mismo, tu dedo está en el osito.", cap="Estás en *EL OSITO*", hold=0.6),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a alguien que no crea en la magia.", cap="¿He *ACERTADO*?"),
])


def ov_none(c, t, P):
    pass


VIDEOS = {"5301": V5301, "5302": V5302, "5303": V5303, "5304": V5304}
OVS = {"5301": ov_moon, "5302": ov_bro, "5303": ov_cat, "5304": ov_none}


def make_scene(k, V):
    def scene(c, t, P):
        V["scene"](c, t, P, V)
        OVS[k](c, t, P)
    return scene


if __name__ == "__main__":
    arg = sys.argv[1]
    if arg == "check":
        sys.path.insert(0, '/home/claude/tts2'); import check_voice
        keys = list(VIDEOS) if len(sys.argv) < 3 else sys.argv[2].split(",")
        for k in keys:
            V = VIDEOS[k]; vo = V.get("voices", {}).get("nar")
            print(k, check_voice.check(V['segs'], speed=vo[1] if vo else 1.1, voice=vo[0] if vo else None), flush=True)
        print("FALLBACK", getattr(K.voice, "FALLBACK_USED", None))
        raise SystemExit
    if arg == "dur":
        for k, V in VIDEOS.items():
            P = K.plan(V); tot = P["total"]
            print(k, round(tot, 1), "AVISO: >35 s" if tot > 35 else "ok", {kk: round(v[0], 1) for kk, v in P["tl"].items()}); K.hook_lint(V)
        raise SystemExit
    keys = list(VIDEOS) if arg == "all" else arg.split(",")
    pv = "auto" if len(sys.argv) > 2 else None
    for k in keys:
        K.run(VIDEOS[k], make_scene(k, VIDEOS[k]), OUT, preview=pv)
