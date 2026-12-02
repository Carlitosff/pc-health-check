"""Producción 02/12/2026 — RETO 10.000, día 3. 2D (este archivo) + mito 3D (mito_kilos.py) + CIUDAD (ciudad_guion_4009_ciudad_345.py).
  4001 EXPLOTAR · RANKING TOP 5 con el nº 1 al final (el formato con más envíos/1.000 de los últimos 7 días: top 5 animales 3,68/1k, 4 envíos).
       '¿Qué es lo más sucio de tu casa?' NSF International, estudio 'Germiest Places in the Home' (2011): 22 familias pasaron bastoncillo
       por 30 superficies; bacterias coliformes ('includes Salmonella and E. coli'): >75 % de bayetas/estropajos, 45 % fregaderos,
       32 % encimeras, 27 % portacepillos, 18 % tablas de cortar; 'smooth, cold surfaces—such as keys, money, computer keyboards, and game
       controllers—tended to harbor far fewer germs'. VOZ NUEVA (A/B).
  4002 EXPLORAR · MISTERIO sin resolver / storytime (no publicado en 7 días): el Mary Celeste (ver bloque).
  4004 EXPLORAR · CALENDARIO / dato de la semana: Gemínidas 2026 (ver bloque)."""
import math, sys
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K, hc
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80


def seg(P, t):
    sg = K.seg_at(P, t)
    return sg["id"], t - sg["a"], sg["b"] - sg["a"]


def ease_io(x):
    x = clamp(x); return x * x * (3 - 2 * x)


def rect(c, x, y, w, h, col, r=0):
    if r:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r), fill(col))
    else:
        c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fill(col))


# ============================ 4001 top 5: lo más sucio de tu casa (NSF 2011)
RANK = [(5, "🔪", "TABLA DE CORTAR", 18, "18 %"), (4, "🪥", "PORTACEPILLOS", 27, "27 %"), (3, "🍳", "ENCIMERA", 32, "32 %"),
        (2, "🚰", "FREGADERO", 45, "45 %"), (1, "🧽", "BAYETA / ESTROPAJO", 76, "+75 %")]
assert [r[3] for r in RANK] == sorted(r[3] for r in RANK)


def reveal_g(sid, lt, d):
    if sid == "h":
        return 0, None
    if sid == "s1":
        return (0, None) if lt < d * .55 else (1, lt - d * .55)
    if sid == "s2":
        return (2, lt - .9) if lt < d * .5 else (3, lt - d * .5)
    if sid == "s3":
        return (3, None) if lt < d * .55 else (4, lt - d * .55)
    if sid == "s4":
        return 5, lt - .9
    return 5, 9


def germs(c, t, n=60, a=1.0, seed=3, col=GREEN):
    rng = np.random.default_rng(seed)
    for i in range(n):
        x0, y0, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(10, 34)
        x = x0 + 40 * math.sin(t * .7 + i); y = (y0 - t * rng.uniform(15, 50)) % H
        c.drawCircle(x, y, r, fill(with_alpha(col, .10 * a)))
        c.drawCircle(x, y, r, stroke(with_alpha(col, .35 * a), 3))
        for k in range(6):
            ang = k * math.pi / 3 + t + i
            c.drawLine(x + r * math.cos(ang), y + r * math.sin(ang), x + (r + 9) * math.cos(ang), y + (r + 9) * math.sin(ang), stroke(with_alpha(col, .35 * a), 3))


def s_germs(c, t, P, V):
    sid, lt, d = seg(P, t)
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [0xFF0E1E1A, 0xFF04080A])))
    germs(c, t, a=1.0 if sid in ("h", "s4") else .55)
    n, la = reveal_g(sid, lt, d)
    if sid == "s1" and lt < d * .55:
        # el experimento: bastoncillo que pasa por una superficie y una placa que se llena de colonias
        k = clamp(lt / (d * .5))
        rect(c, 140, 1060, W - 280, 260, 0xFF3A4048, 26)
        sx = 200 + (W - 400) * (.5 + .5 * math.sin(lt * 4))
        c.save(); c.translate(sx, 1000); c.rotate(-25)
        rect(c, -8, -260, 16, 260, 0xFFEFEFEF, 8); c.drawCircle(0, 0, 26, fill(0xFFFFFFFF)); c.restore()
        c.drawCircle(W / 2, 1560, 150, fill(0x33FFFFFF)); c.drawCircle(W / 2, 1560, 150, stroke(0xAAFFFFFF, 5))
        rng = np.random.default_rng(9)
        for i in range(int(60 * k)):
            a_, r_ = rng.uniform(0, 6.283), 130 * math.sqrt(rng.uniform())
            c.drawCircle(W / 2 + r_ * math.cos(a_), 1560 + r_ * math.sin(a_), rng.uniform(4, 11), fill(0xFFE8D36A))
        hc.big(c, "22 FAMILIAS · 30 COSAS", W / 2, 860, 64, WHITE, 1.0, outline=10)
        return
    for i, (pos, em, name, num, lab) in enumerate(RANK if sid != "h" else []):
        y = 880 + (pos - 1) * 150
        shown = i < n
        rect(c, 70, y - 60, W - 140, 120, 0x22FFFFFF if not shown else 0x44FFFFFF, 22)
        draw_text(c, f"{pos}", 125, y + 22, 64, GOLD if pos == 1 else WHITE)
        if shown:
            k = 1.0 if (i < n - 1 or la is None) else ease_out(clamp(la / .5))
            K.emoji(c, em, 240, y, 92 * (.5 + .5 * k), alpha=k)
            draw_text(c, name, 330 + 190, y - 6, 40 if len(name) < 16 else 34, WHITE, shadow=False)
            bw = (W - 520) * num / 76 * k
            rect(c, 310, y + 22, max(10, bw), 18, RED if pos <= 2 else GOLD, 9)
            draw_text(c, lab, W - 170, y - 6, 42, RED if pos <= 2 else GOLD, shadow=False)
        else:
            draw_text(c, "?", 240, y + 20, 70, 0x66FFFFFF, shadow=False)
    if sid == "s3" and lt < d * .55:
        # re-gancho: lo que creías más sucio sale casi limpio
        c.drawPaint(skia.Paint(Color=with_alpha(0xFF000000, .6)))
        for j, em in enumerate(["🔑", "💶", "🎮", "⌨️"]):
            kk = ease_out(clamp((lt - .25 * j) / .4))
            x = 200 + j * 227
            K.emoji(c, em, x, 1180, 170 * kk, alpha=kk)
            if lt > .25 * j + .5:
                hc.big(c, "✓", x + 60, 1290, 90, GREEN, 1.0, outline=8)
        hc.big(c, "CASI LIMPIOS", W / 2, 1460, 92, GREEN, 1.0, outline=12)
    if la is not None and 0 <= la < 1.6 and n > 0:
        pos, em, name, num, lab = RANK[n - 1]
        a = 1 - ease_io((la - 1.0) / .6)
        s = K.ease_back(clamp(la / .35), 2.2)
        c.drawPaint(skia.Paint(Color=with_alpha(0xFF000000, .55 * a)))
        K.glow(c, W / 2, 1180, 300, RED if pos <= 2 else GOLD, .7 * a)
        K.emoji(c, em, W / 2, 1180, 380 * s, alpha=a)
        hc.big(c, lab, W / 2, 1480, 120, RED if pos <= 2 else GOLD, a, outline=12)
    if sid == "h":
        for j, em in enumerate(["🚽", "📱", "🔑", "💶", "🧽"]):
            ang = t * 1.2 + j * 2 * math.pi / 5
            K.emoji(c, em, W / 2 + 330 * math.cos(ang), 1180 + 230 * math.sin(ang), 170, alpha=.9)
        hc.big(c, "?", W / 2, 1240, 260, GOLD, 1.0, outline=14)


V4001 = dict(slug="4001_top5_lo_mas_sucio", accent=GOLD, drone=0.02, scene=s_germs, mood="misterio", music=0.035, voices=K.VOICES_NEW,
             send="A QUIEN NUNCA CAMBIA LA BAYETA", dare=("s2", "MÁNDASELO A TU COMPI DE PISO", 1840),
             rehook=("s3", "LO QUE CREÍAS MÁS SUCIO…"), reveal=("s4", "EL Nº 1"),
             sfx=[("s1", "e0.4", "bubble", .15), ("s2", .9, "click", .2), ("s4", .9, "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿Qué es lo más sucio de tu casa? El número uno lo tocas todos los días.",
         cap="¿Lo más *SUCIO* de tu casa?", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="Veintidós familias analizaron treinta cosas de su casa. Número cinco, la tabla de cortar.",
         cap="5. Tabla de cortar: | *18 %*", hold=0.25),
    dict(id="s2", who="nar", cut=True, say="Cuatro, el vaso de los cepillos de dientes. Y tres, la encimera de la cocina.",
         cap="4. Portacepillos *27 %* | 3. Encimera *32 %*", hold=0.25),
    dict(id="s3", who="nar", cut=True, say="Las llaves, el dinero y el mando salieron casi limpios. El número dos es el fregadero.",
         cap="2. *EL FREGADERO*: | 45 %", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Y el número uno es la bayeta: más de tres de cada cuatro tenían bacterias de la familia de la salmonela.",
         cap="1. *LA BAYETA*: | más del 75 %", hold=0.4),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien nunca cambia la bayeta, y comenta cada cuánto la cambias tú.",
         cap="¿Cada cuánto la cambias? | *COMENTA*"),
])


def ov_germs(c, t, P):
    sid, lt, d = seg(P, t)
    if sid in ("s1", "s4") and lt > 1.6:
        K.tag(c, W / 2, 1840, "NSF INTERNATIONAL · ESTUDIO DE 2011", lt - 1.6, accent=WHITE, size=28)


# ============================ 4002 MISTERIO: el Mary Celeste (EXPLORAR, voz nueva)
# Fuentes: Royal Museums Greenwich ('The mystery of the Mary Celeste'): 'On 4 December 1872, the crew of the brigantine Dei Gratia sighted a ship
# adrift in the Atlantic near the Azores'; 'left New York on 7 November 1872, heading for Genoa'; 'Captain Benjamin Briggs, his wife Sarah and their
# two-year-old daughter Sophia'; 'crew numbered seven'; 'around 1,700 barrels of high-grade alcohol'; 'sails were partially set'; 'the only items
# missing were the ship's papers and Briggs' navigational instruments'; 'the missing boat'; 'log slate ... final entry for the morning of 25 November';
# 'nobody on board was ever seen again'; 'J. Habakuk Jephson's Statement' (Conan Doyle, Cornhill 1884). Britannica: '10 people', 'seaworthy',
# 'the sounding rod ... was discovered on deck', 'A more likely scenario is that Captain Briggs erroneously believed his ship was taking on too much water'.
from datetime import date
assert (date(1872, 12, 4) - date(1872, 11, 25)).days == 9 and 3 + 7 == 10


def lerp_col(a, b, k):
    ca = [(a >> s) & 255 for s in (24, 16, 8, 0)]; cb = [(b >> s) & 255 for s in (24, 16, 8, 0)]
    v = [int(x + (y - x) * k) for x, y in zip(ca, cb)]
    return (v[0] << 24) | (v[1] << 16) | (v[2] << 8) | v[3]


def sea(c, t, y0=1250):
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, y0)], [0xFF2A3550, 0xFF8A6A72])))
    K.glow(c, W * .72, y0 - 120, 380, 0xFFFFB070, .35)
    c.drawCircle(W * .72, y0 - 120, 90, fill(with_alpha(0xFFFFD9A0, .5)))
    for k in range(9):
        y = y0 + k * k * 9 + k * 30
        p = skia.Path(); p.moveTo(0, H)
        for x in range(0, W + 41, 40):
            p.lineTo(x, y + 10 * (1 + k * .4) * math.sin(x * .012 * (1 - k * .05) + t * (1.4 - k * .08) + k))
        p.lineTo(W, H); p.close()
        c.drawPath(p, fill(lerp_col(0xFF1E3550, 0xFF07101C, k / 8)))


def ship(c, x, y, s, t, boat=False):
    c.save(); c.translate(x, y); c.rotate(4 * math.sin(t * 1.1)); c.scale(s, s)
    hull = skia.Path(); hull.moveTo(-260, -40); hull.lineTo(270, -40); hull.lineTo(200, 40); hull.lineTo(-220, 40); hull.close()
    c.drawPath(hull, fill(0xFF120C10))
    for mx in (-90, 90):
        c.drawRect(skia.Rect.MakeXYWH(mx - 6, -420, 12, 380), fill(0xFF120C10))
        for j, (w_, y_) in enumerate(((150, -400), (130, -300), (110, -200))):
            torn = 0 if (mx + j) % 3 else 1
            sp = skia.Path(); flap = 10 * math.sin(t * 3 + j + mx)
            sp.moveTo(mx - w_ / 2, y_); sp.lineTo(mx + w_ / 2, y_); sp.lineTo(mx + w_ / 2 + flap, y_ + 80 - 30 * torn); sp.lineTo(mx - w_ / 2 + flap, y_ + 80); sp.close()
            c.drawPath(sp, fill(0xEED8CBB0 if not torn else 0xAAB8A890))
    c.drawLine(-260, -40, -90, -420, stroke(0xFF120C10, 4)); c.drawLine(270, -40, 90, -420, stroke(0xFF120C10, 4))
    if boat:
        c.drawRect(skia.Rect.MakeXYWH(-60, -75, 120, 34), stroke(RED, 7))
    c.restore()


def fog(c, t, a=.5):
    for i in range(7):
        x = (i * 260 + t * 30) % (W + 600) - 300
        c.drawOval(skia.Rect.MakeXYWH(x, 1050 + 40 * math.sin(i), 700, 160), fill(with_alpha(0xFFC8C8D8, .10 * a)))


def s_celeste(c, t, P, V):
    sid, lt, d = seg(P, t)
    sea(c, t)
    sx = W / 2 + 60 * math.sin(t * .3)
    sc = {"h": .95 + .02 * t, "s1": .8, "s2": .55, "s3": 1.0, "s4": .5, "cta": .6}.get(sid, .7)
    ship(c, sx, 1270, sc, t, boat=(sid == "s3"))
    fog(c, t, 1.4 if sid in ("h", "s4") else .8)
    if sid == "h":
        hc.big(c, "0 PERSONAS", W / 2, 1560, 110, RED, 1.0, outline=14)
    if sid == "s1" and lt > .6:
        K.pill(c, W / 2, 820, "4 DIC 1872 · AZORES", 54, bg=0xEE000000, fg=GOLD, scale=K.ease_back(clamp((lt - .6) / .3)))
    if sid == "s2":
        c.drawPaint(skia.Paint(Color=0x88000000))
        ems = ["🧔", "👩", "👧"] + ["🧍"] * 7
        for i, em in enumerate(ems):
            kk = ease_out(clamp((lt - .12 * i) / .35))
            K.emoji(c, em, 170 + (i % 5) * 185, 900 + (i // 5) * 230, 150 * kk, alpha=kk)
        if lt > d * .55:
            k2 = ease_out(clamp((lt - d * .55) / .4))
            for j in range(8):
                K.emoji(c, "🛢️", 150 + j * 112, 1440, 110 * k2, alpha=k2)
            K.pill(c, W / 2, 1600, "1.700 BARRILES · INTACTOS", 46, bg=0xEE000000, fg=GOLD, scale=k2)
    if sid == "s3":
        c.drawPaint(skia.Paint(Color=0x77000000))
        for i, (em, lab) in enumerate((("🛶", "EL BOTE"), ("📜", "LOS PAPELES"), ("🧭", "LOS INSTRUMENTOS"))):
            kk = ease_out(clamp((lt - .5 - i * d * .18) / .35))
            y = 830 + i * 190
            K.emoji(c, em, 230, y, 140 * kk, alpha=kk)
            draw_text(c, lab, 640, y + 20, 56, WHITE)
            if kk > .9:
                hc.big(c, "✗", 230, y + 40, 150, RED, 1.0, outline=8)
    if sid == "s4":
        c.drawPaint(skia.Paint(Color=0x55000000))
        rect(c, W / 2 - 300, 820, 600, 380, 0xFF2A2E33, 20); rect(c, W / 2 - 280, 840, 560, 340, 0xFF1A1D20, 14)
        draw_text(c, "25 NOV", W / 2, 1000, 120, 0xFFE8E8E8, shadow=False)
        n = int(clamp(lt / (d * .6)) * 9)
        draw_text(c, f"+{n} DÍAS", W / 2, 1130, 72, GOLD, shadow=False)
    if sid == "cta":
        for i, (em, lab) in enumerate((("☠️", "PIRATAS"), ("🔪", "MOTÍN"), ("🌊", "CREYÓ QUE SE HUNDÍA"))):
            kk = ease_out(clamp((lt - .3 * i) / .35))
            y = 800 + i * 115
            K.emoji(c, em, 200, y, 90 * kk, alpha=kk)
            draw_text(c, lab, 620, y + 18, 48, WHITE)


V4002 = dict(slug="4002_misterio_mary_celeste", accent=GOLD, drone=0.03, scene=s_celeste, mood="misterio", music=0.04, voices=K.VOICES_NEW,
             send="A TU AMIGO DE LOS MISTERIOS", rehook=("s3", "PERO FALTABAN 3 COSAS"), reveal=("s4", "EL FINAL"),
             sfx=[("s3", "e0.0", "click", .18)], segs=[
    dict(id="h", who="nar", say="Este barco apareció a la deriva, intacto, y sin nadie a bordo.",
         cap="Apareció *SIN NADIE* a bordo", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="Diciembre de mil ochocientos setenta y dos, cerca de las Azores: el Mary Celeste navega solo.",
         cap="*1872* · cerca de | las *AZORES*", hold=0.25),
    dict(id="s2", who="nar", cut=True, say="Iban diez personas, entre ellas una niña de dos años. Y sus cosas seguían allí, intactas.",
         cap="*10* personas | y una niña de *2 años*", hold=0.25),
    dict(id="s3", who="nar", cut=True, say="Pero faltaban tres cosas: el bote, los papeles del barco, y los instrumentos del capitán.",
         cap="Faltaba *EL BOTE*", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="La última nota era de nueve días antes. Y a ninguno de los diez se le volvió a ver jamás.",
         cap="*Nunca* se les | volvió a ver", hold=0.4),
    dict(id="cta", who="nar", cut=True, say="¿Piratas, motín, o creyó que se hundía? Comenta tu teoría, y mándaselo a tu amigo más curioso.",
         cap="¿Tu teoría? | *COMENTA*"),
])


def ov_celeste(c, t, P):
    sid, lt, d = seg(P, t)
    if sid in ("s1", "s4") and lt > 1.4:
        K.tag(c, W / 2, 1840, "ROYAL MUSEUMS GREENWICH · BRITANNICA", lt - 1.4, accent=WHITE, size=28)


# ============================ 4004 CALENDARIO: Gemínidas 2026 (EXPLORAR, supertonic:4)
# Fuentes: Royal Museums Greenwich ('Geminid meteor shower 2026'): 'active between 4-20 December and will peak on 14 December'; 'a peak rate of up to
# 120 meteors per hour'; 'the Moon is a waxing crescent. The Moon will set at around 9.20pm'; 'leftover bits and pieces of the asteroid known as 3200
# Phaethon'; 'the one major shower that shows good activity before midnight'. IGN (astronomia.ign.es): 'In 2026 the peak of the activity will be on
# December 14, centered at 14h universal time'; Luna 'around 20%', 'it will set at the beginning of the night'. Star Walk: mejor la noche del 13 al 14
# o del 14 al 15.
RAD = (W * .62, 520)


def sky(c, t):
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [0xFF040818, 0xFF101C3A])))
    rng = np.random.default_rng(5)
    for i in range(260):
        x, y, r = rng.uniform(0, W), rng.uniform(0, 1500), rng.uniform(1, 3.2)
        c.drawCircle(x, y, r, fill(with_alpha(WHITE, .35 + .5 * abs(math.sin(t * 2 + i)))))
    p = skia.Path(); p.moveTo(0, H)
    for x in range(0, W + 21, 20):
        p.lineTo(x, 1500 - 120 * math.sin(x * .004 + 1) - 60 * math.sin(x * .013))
    p.lineTo(W, H); p.close(); c.drawPath(p, fill(0xFF03050C))


def meteors(c, t, rate=1.0, seed=11):
    rng = np.random.default_rng(seed)
    for i in range(60):
        t0 = rng.uniform(0, 8); ang = rng.uniform(0, 2 * math.pi); r0 = rng.uniform(60, 260); L = rng.uniform(200, 520)
        u = ((t * rate - t0) % 8) / .6
        if 0 <= u <= 1:
            sx, sy = RAD[0] + r0 * math.cos(ang), RAD[1] + r0 * math.sin(ang)
            hx, hy = sx + L * u * math.cos(ang), sy + L * u * math.sin(ang)
            tx, ty = sx + L * max(0, u - .35) * math.cos(ang), sy + L * max(0, u - .35) * math.sin(ang)
            a = math.sin(u * math.pi)
            pt = skia.Paint(AntiAlias=True, StrokeWidth=5, Style=skia.Paint.kStroke_Style, StrokeCap=skia.Paint.kRound_Cap,
                            Shader=skia.GradientShader.MakeLinear([(tx, ty), (hx, hy)], [0x00FFFFFF, with_alpha(0xFFE8F4FF, a)]))
            c.drawLine(tx, ty, hx, hy, pt)
            c.drawCircle(hx, hy, 6, fill(with_alpha(WHITE, a)))


def s_geminidas(c, t, P, V):
    sid, lt, d = seg(P, t)
    sky(c, t)
    meteors(c, t, {"h": 2.5, "s1": 2.0, "s2": 1.2, "s3": .6, "s4": 2.0, "cta": 2.5}.get(sid, 1))
    if sid == "h":
        hc.big(c, "100 / HORA", W / 2, 1640, 120, GOLD, 1.0, outline=14)
    if sid == "s1":
        k = ease_out(clamp((lt - .3) / .5))
        rect(c, W / 2 - 230, 760, 460, 380, 0xFFF4EFE6, 26); rect(c, W / 2 - 230, 760, 460, 100, RED, 26); rect(c, W / 2 - 230, 820, 460, 40, RED)
        draw_text(c, "DICIEMBRE", W / 2, 830, 52, WHITE, shadow=False)
        draw_text(c, "13–14", W / 2, 1040, int(150 * (.6 + .4 * k)), 0xFF10131F, shadow=False)
        if lt > d * .5:
            K.pill(c, W / 2, 1620, "HASTA 120 POR HORA", 56, bg=0xEE000000, fg=GOLD, scale=K.ease_back(clamp((lt - d * .5) / .3)))
    if sid == "s2":
        y = 700 + 800 * ease_io(lt / d)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(0, 0, W, 1420))
        c.drawCircle(250, y, 80, fill(0xFFF4EFD8)); c.drawCircle(285, y - 15, 72, fill(0xFF0A1330)); c.restore()
        if lt > d * .55:
            K.pill(c, W / 2, 1620, "LA LUNA SE ESCONDE PRONTO", 48, bg=0xEE000000, fg=CYAN, scale=K.ease_back(clamp((lt - d * .55) / .3)))
    if sid == "s3":
        c.drawOval(skia.Rect.MakeXYWH(90, 700, W - 180, 560), stroke(0x55FFFFFF, 3))
        K.glow(c, W / 2 + 120, 980, 120, 0xFFFFD060, .9); c.drawCircle(W / 2 + 120, 980, 40, fill(0xFFFFE080))
        a = lt * 1.2
        for j in range(40):
            b = a - j * .05
            c.drawCircle(W / 2 + (W / 2 - 90) * math.cos(b), 980 + 280 * math.sin(b), 5, fill(with_alpha(0xFFE0C8A0, 1 - j / 40)))
        K.emoji(c, "🪨", W / 2 + (W / 2 - 90) * math.cos(a), 980 + 280 * math.sin(a), 110)
        if lt > d * .45:
            K.pill(c, W / 2, 1620, "ASTEROIDE FAETÓN", 52, bg=0xEE000000, fg=GOLD, scale=K.ease_back(clamp((lt - d * .45) / .3)))
    if sid == "s4" and lt > .5:
        K.pill(c, W / 2, 1620, "DESDE LAS 22:00 · SIN LUCES", 48, bg=0xEE000000, fg=WHITE, scale=K.ease_back(clamp((lt - .5) / .3)))
    if sid == "cta":
        K.emoji(c, "🧑‍🤝‍🧑", W / 2, 1600, 200)


V4004 = dict(slug="4004_geminidas_2026", accent=GOLD, drone=0.02, scene=s_geminidas, mood="luz", music=0.04,
             send="A QUIEN QUIERES QUE LAS VEA CONTIGO", dare=("s2", "MÁNDASELO A TU PAREJA", 1840),
             rehook=("s3", "Y NO VIENEN DE UN COMETA"),
             segs=[
    dict(id="h", who="nar", say="¿Has visto alguna vez cien estrellas fugaces en una hora?",
         cap="¿*100* estrellas fugaces | en una hora?", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="Las noches del trece y del catorce de diciembre llegan las Gemínidas, con hasta ciento veinte estrellas fugaces por hora.",
         cap="*13 y 14* de diciembre", hold=0.25),
    dict(id="s2", who="nar", cut=True, say="Y este año la Luna se esconde pronto, así que el cielo estará oscuro.",
         cap="La Luna se *ESCONDE*", hold=0.25),
    dict(id="s3", who="nar", cut=True, say="Lo más raro es que no vienen de un cometa, sino de los restos de un asteroide, el Faetón.",
         cap="Vienen de un *ASTEROIDE*", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Y se ven antes de medianoche: sal a partir de las diez, lejos de las luces.",
         cap="Desde las *10 de la noche*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a la persona con la que quieres verlas, y comenta desde dónde las vas a mirar.",
         cap="¿Desde dónde? | *COMENTA*"),
])


def ov_gem(c, t, P):
    sid, lt, d = seg(P, t)
    if sid in ("s1", "s3") and lt > 1.6:
        K.tag(c, W / 2, 1840, "ROYAL MUSEUMS GREENWICH · IGN", lt - 1.6, accent=WHITE, size=28)


VIDEOS = {"4001": V4001, "4002": V4002, "4004": V4004}
OVERLAYS = {"4001": ov_germs, "4002": ov_celeste, "4004": ov_gem}


def make_scene(V, key):
    def scene(c, t, P):
        V["scene"](c, t, P, V)
        if key in OVERLAYS:
            OVERLAYS[key](c, t, P)
    return scene


if __name__ == "__main__":
    arg = sys.argv[1]
    keys = list(VIDEOS) if len(sys.argv) < 3 or sys.argv[2] in ("prev",) else sys.argv[2].split(",")
    if arg == "check":
        sys.path.insert(0, '/home/claude/tts2'); import check_voice
        for k in keys:
            V = VIDEOS[k]; vo = V.get("voices", {}).get("nar")
            print(k, check_voice.check(V['segs'], speed=vo[1] if vo else 1.1, voice=vo[0] if vo else None))
        raise SystemExit
    if arg == "dur":
        for k in keys:
            V = VIDEOS[k]; P = K.plan(V); print(k, round(P["total"], 1), {kk: round(v[0], 1) for kk, v in P["tl"].items()}); K.hook_lint(V)
        raise SystemExit
    ks = list(VIDEOS) if arg == "all" else arg.split(",")
    pv = "auto" if len(sys.argv) > 2 and sys.argv[2] == "prev" else None
    for k in ks:
        V = VIDEOS[k]
        K.run(V, make_scene(V, k), OUT, preview=pv)
