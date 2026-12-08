"""Producción 08/12/2026 — RETO 10.000, día 9 (martes, festivo). Todo 2D. Voz: core.VOICES (= supertonicR:5, ganadora del A/B).
MEJORA DEL DÍA (motor v49): `rebus()` = reto 'ADIVINA CON EMOJIS' reutilizable (fichas de emoji que caen con rebote, cuenta atrás por nivel con aro,
  cartel de cine con bombillas `marquee()` para la solución, marcador de aciertos) y `odds_bars()` = comparador de probabilidades '1 entre N'
  (barras proporcionales a la probabilidad con assert del cociente). `dice()` y `lock5()` (candado de 5 ruedas que giran) para retos de azar.
  4601 EXPLOTAR · TOP 5 de animales: '¿qué animal vive MENOS?' (IFAW 11/04/2024 + Live Science 10/09/2023): ratón en libertad 3–4 meses ·
       camaleón de Labord 2–3 meses · gobio pigmeo hasta 59 días (vertebrado que menos vive) · gastrotrico ~10 días de media ·
       efímera Dolania americana: hembra adulta 5 minutos (las larvas de efímera, hasta 2 años bajo el agua).
  4602 EXPLORAR · ¿QUÉ ES MÁS PROBABLE? con voto (formato nuevo): Gordo (1 entre 100.000; sorteo 22/12/2026, 400.000 €/décimo, ARA 04/12/2026;
       El Español 2023: 'de 1 entre 100.000') frente a 6 seises (1/46.656) y 16–17 caras (1/65.536 y 1/131.072). Cálculo propio con assert.
  4503 (reprogramado: el 07/12 17:30 dio ERROR timeout en Metricool) EXPLOTAR · ¿qué harías tú? millón o moneda.
  4604 EXPLORAR · ADIVINA LA PELI DE NAVIDAD CON EMOJIS (formato nuevo): Solo en casa · El Grinch · Polar Express · Pesadilla antes de Navidad."""
import math, sys, random
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, vgrad, stars, snow
from dia_20261206 import ticket
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB18CFF; TEAL = 0xFF2DD4BF


# ============================ 4601 ranking: ¿qué animal vive MENOS?
# (pos, emoji o None, nombre, días aproximados para la barra, etiqueta)
RANK = [(5, "🐭", "RATÓN EN LIBERTAD", 105, "3–4 meses"), (4, "🦎", "CAMALEÓN DE LABORD", 75, "2–3 meses"),
        (3, "🐟", "GOBIO PIGMEO", 59, "≤ 59 días"), (2, "🔬", "GASTROTRICO", 10, "≈ 10 días"), (1, None, "EFÍMERA (ADULTA)", 5 / 1440, "5 MINUTOS")]
assert [r[3] for r in RANK] == sorted((r[3] for r in RANK), reverse=True)
MAXD = 105


def mayfly(c, x, y, s, t, a=1.0):
    """Efímera dibujada (no hay emoji): cuerpo curvo, alas en vela que tiemblan y tres colas largas."""
    c.save(); c.translate(x, y); c.scale(s, s)
    col = with_alpha(0xFFE9D9A8, a)
    for k, ang in enumerate((-.25, 0, .25)):  # colas
        p = skia.Path(); p.moveTo(-60, 10)
        p.cubicTo(-140, 20 + 30 * ang, -200, 40 + 120 * ang, -260, 30 + 200 * ang)
        c.drawPath(p, stroke(with_alpha(0xFFD8C690, a), 4))
    p = skia.Path(); p.moveTo(-70, 12); p.cubicTo(-20, -10, 40, -12, 80, -2); p.cubicTo(40, 18, -20, 26, -70, 12)
    c.drawPath(p, fill(col))
    c.drawCircle(88, -4, 16, fill(col)); c.drawCircle(96, -8, 6, fill(with_alpha(0xFF222222, a)))
    fl = 6 * math.sin(t * 30)
    for dx, h in ((0, 170), (30, 120)):
        w = skia.Path(); w.moveTo(10 + dx, -6); w.cubicTo(-10 + dx, -h * .6, 20 + dx, -h + fl, 60 + dx, -h + fl); w.cubicTo(70 + dx, -h * .5, 50 + dx, -20, 30 + dx, -6)
        c.drawPath(w, fill(with_alpha(0x88D6EEFF, a))); c.drawPath(w, stroke(with_alpha(0xCCFFFFFF, a), 2))
    for i in range(3):
        c.drawLine(20 + 25 * i, 14, 10 + 25 * i, 50, stroke(col, 4))
    c.restore()


def rank_reveal(sid, lt, d):
    if sid == "h":
        return 0, None
    if sid == "s1":
        return (1, lt - .5) if lt < d * .5 else (2, lt - d * .5)
    return {"s2": (3, lt - .5), "s3": (4, lt - .5), "s4": (5, lt - .5)}.get(sid, (5, 9))


def critter(c, em, x, y, size, t, a=1.0):
    if em is None:
        mayfly(c, x, y, size / 260, t, a)
    else:
        K.emoji(c, em, x, y, size, alpha=a)


def s_short(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF1B2A12, 0xFF060B04)
    # partículas de polen / bichitos al contraluz
    for i in range(40):
        r = random.Random(i)
        x = (r.uniform(0, W) + 30 * math.sin(t * .7 + i)) % W; y = (r.uniform(0, H) - t * r.uniform(10, 40)) % H
        c.drawCircle(x, y, r.uniform(2, 5), fill(0x55FFE9A8))
    if sid == "h":
        cx, cy = W / 2, 1120
        K.glow(c, cx, cy, 380, GOLD, .4)
        # cronómetro de 5 minutos que se vacía a toda prisa
        frac = 1 - (t * .35) % 1
        c.drawCircle(cx, cy, 300, fill(0xCC0B0D14))
        c.drawArc(skia.Rect.MakeXYWH(cx - 276, cy - 276, 552, 552), -90, 360 * frac, True, fill(with_alpha(RED, .35)))
        c.drawCircle(cx, cy, 300, stroke(WHITE, 12))
        mayfly(c, cx + 20, cy + 20 + 14 * math.sin(t * 4), 1.15, t)
        draw_text(c, "TODA SU VIDA DE ADULTA:", W / 2, 1530, 54, WHITE)
        draw_text(c, "5 MINUTOS", W / 2, 1650, 110, GOLD, outline=10)
        return
    n, la = rank_reveal(sid, lt, d)
    for i, (pos, em, name, days, lab) in enumerate(RANK):
        y = 860 + (pos - 1) * 150
        shown = i < n
        rect(c, 60, y - 62, W - 120, 124, 0x22FFFFFF if not shown else 0x3DFFFFFF, 24)
        draw_text(c, f"{pos}", 115, y + 22, 64, GOLD if pos == 1 else WHITE)
        if shown:
            k = 1.0 if (i < n - 1 or la is None) else ease_out(clamp(la / .5))
            critter(c, em, 230, y, 96 * (.5 + .5 * k), t, a=k)
            draw_text(c, name, 310, y - 10, 34, WHITE, align="left", shadow=False)
            rect(c, 310, y + 18, W - 580, 20, 0x33FFFFFF, 10)
            rect(c, 310, y + 18, max(8, (W - 580) * days / MAXD * k), 20, TEAL if pos > 1 else RED, 10)
            draw_text(c, lab, W - 85, y + 30, 36, GOLD if pos == 1 else TEAL, align="right", shadow=False)
        else:
            draw_text(c, "?", 230, y + 22, 72, 0x66FFFFFF, shadow=False)
    draw_text(c, "LO QUE DURA SU VIDA", W / 2, 1650, 30, 0x99FFFFFF, shadow=False)
    if la is not None and 0 <= la < 1.6 and n > 0:
        pos, em, name, days, lab = RANK[n - 1]
        a = 1 - ease_io((la - 1.0) / .6)
        s = K.ease_back(clamp(la / .35), 2.2)
        c.drawPaint(skia.Paint(Color=with_alpha(0xFF000000, .55 * a)))
        K.glow(c, W / 2, 1180, 300, GOLD if pos == 1 else TEAL, .7 * a)
        critter(c, em, W / 2, 1150, 380 * s, t, a=a)
        draw_text(c, lab, W / 2, 1450, 110 * s, GOLD if pos == 1 else TEAL, alpha=a, outline=12)
    if sid == "s4" and lt > d * .55:
        # el giro: hasta 2 años bajo el agua como larva
        a = ease_out(clamp((lt - d * .55) / .5))
        rect(c, 110, 1560, W - 220, 120, 0xFF060B04, 26)
        rect(c, 110, 1560, W - 220, 120, with_alpha(0xEE0B2A3A, a), 26)
        draw_text(c, "ANTES: HASTA 2 AÑOS BAJO EL AGUA", W / 2, 1635, 40, with_alpha(CYAN, a), shadow=False)


V4601 = dict(slug="4601_top5_vive_menos", accent=GOLD, drone=0.02, scene=s_short, mood="misterio", music=0.035, voices=K.VOICES,
             send="A QUIEN DICE QUE EL FINDE VUELA", dare=("s2", "MÁNDASELO A QUIEN NO TIENE TIEMPO", 1840),
             rehook=("s3", "EL Nº 1 NO LLEGA A UNA HORA"), reveal=("s4", "EL Nº 1"),
             sfx=[("s1", .5, "click", .2), ("s2", .5, "click", .2), ("s3", .5, "click", .2), ("s4", .5, "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿Qué animal vive menos? El número uno vive cinco minutos.",
         cap="¿Qué animal *VIVE MENOS*?", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="Cinco: un ratón en libertad, unos tres meses. Cuatro: el camaleón de Labord, dos o tres.",
         cap="4. Camaleón: | *2–3 meses*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Tres: el gobio pigmeo, un pez que no llega a dos meses. Ningún vertebrado vive menos.",
         cap="3. Gobio pigmeo: | *< 2 meses*", hold=0.2),
    dict(id="s3", who="nar", cut=True, say="El número dos es un gastrotrico, un bichito microscópico que vive unos diez días.",
         cap="2. *GASTROTRICO*: | unos 10 días", hold=0.25),
    dict(id="s4", who="nar", cut=True, say="Y el uno, la efímera americana: la hembra adulta vive cinco minutos, después de hasta dos años bajo el agua.",
         cap="1. *EFÍMERA*: | 5 minutos", hold=0.35),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien dice que el finde se le pasa volando.",
         cap="Mándaselo a quien dice que | *EL FINDE VUELA*"),
])


def ov_short(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s2" and lt > 2.2:
        K.tag(c, W / 2, 1840, "IFAW 2024 · LIVE SCIENCE 2023", lt - 2.2, accent=WHITE, size=28)
    if sid == "s4" and lt > 2.0 and lt < d * .55:
        K.tag(c, W / 2, 1840, "DOLANIA AMERICANA · LIVE SCIENCE", lt - 2.0, accent=WHITE, size=28)


# ============================ 4602 ¿qué es más probable? el Gordo
GORDO = 100_000
SEISES = 6 ** 6
C16, C17 = 2 ** 16, 2 ** 17
assert SEISES == 46_656 and GORDO / SEISES > 2.1  # 6 seises: más del doble de probable
assert C16 < GORDO < C17  # el Gordo cae entre 16 y 17 caras seguidas
assert 10 ** 5 == GORDO  # = adivinar un número de 5 cifras a la primera


def dice(c, x, y, s, face=6, rot=0.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rect(c, -80, -80, 160, 160, with_alpha(0xFFF7F7F7, a), 30)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-80, -80, 160, 160), 30, 30), stroke(with_alpha(0xFFBBBBBB, a), 4))
    pts = {1: [(0, 0)], 2: [(-40, -40), (40, 40)], 3: [(-40, -40), (0, 0), (40, 40)], 4: [(-40, -40), (40, -40), (-40, 40), (40, 40)],
           5: [(-40, -40), (40, -40), (0, 0), (-40, 40), (40, 40)], 6: [(-40, -45), (40, -45), (-40, 0), (40, 0), (-40, 45), (40, 45)]}[face]
    for px, py in pts:
        c.drawCircle(px, py, 15, fill(with_alpha(RED if face == 6 else INK, a)))
    c.restore()


def odds_bars(c, items, k, y0=1500, hmax=480):
    """v49: barras proporcionales a la PROBABILIDAD (1/N). items = [(etiqueta, N, color)]. La más probable = hmax."""
    pmax = max(1 / n for _, n, _ in items)
    gap = (W - 160) / len(items)
    for i, (lab, n, col) in enumerate(items):
        x = 80 + gap * (i + .5); h = hmax * (1 / n) / pmax * k
        rect(c, x - 110, y0 - h, 220, h, col, 18)
        draw_text(c, f"1 entre {n:,}".replace(",", "."), x, y0 - h - 30, 46, col)
        draw_text(c, lab, x, y0 + 70, 46, WHITE, shadow=False)


def lock5(c, x, y, t, settle, target="?????"):
    """Candado de 5 ruedas: giran y se paran una a una cuando settle (0–1) avanza."""
    rect(c, x - 330, y - 110, 660, 220, 0xFF2B2F3A, 30)
    for i in range(5):
        cx = x - 260 + i * 130
        rect(c, cx - 55, y - 85, 110, 170, 0xFF0B0D14, 16)
        stop = settle * 5 > i + 1
        dig = target[i] if stop else str(int(t * 17 + i * 3) % 10)
        draw_text(c, dig, cx, y + 35, 100, GOLD if stop else WHITE, shadow=False)


def s_prob(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF2A0F3A, 0xFF0A0410)
    snow(c, t, 45, 5, .3)
    if sid in ("h", "s1"):
        ticket(c, 290, 1150 + 10 * math.sin(t * 2), 1.55, rot=-.08)
        draw_text(c, "VS", W / 2 + 10, 1170, 90, WHITE, outline=8)
        for i in range(6):
            dice(c, 690 + (i % 2) * 170, 960 + (i // 2) * 170 + 6 * math.sin(t * 6 + i), .9, face=6 if sid == "s1" or (t * 3 + i) % 2 > 1 else 1 + int(t * 9 + i) % 6, rot=.12 * math.sin(t * 5 + i))
        draw_text(c, "EL GORDO", 290, 920, 62, GOLD)
        draw_text(c, "6 SEISES", 775, 840, 58, WHITE)
        if sid == "s1":
            a = ease_out(clamp((lt - .5) / .4))
            rect(c, 120, 1400, W - 240, 140, with_alpha(0xEE0B0D14, a), 26)
            draw_text(c, "100.000 NÚMEROS · 1 GORDO", W / 2, 1490, 50, with_alpha(GOLD, a), shadow=False)
    elif sid == "s2":
        k = ease_out(clamp((lt - .3) / .9))
        odds_bars(c, [("GORDO", GORDO, GOLD), ("6 SEISES", SEISES, GREEN)], k)
        draw_text(c, "PROBABILIDAD", W / 2, 820, 60, WHITE)
    elif sid == "s3":
        n = min(17, int(lt / max(.1, (d - .6)) * 17) + 1)
        draw_text(c, "CARAS SEGUIDAS", W / 2, 820, 60, WHITE)
        for i in range(17):
            x = 140 + (i % 6) * 160; y = 1000 + (i // 6) * 170
            on = i < n
            c.drawCircle(x, y, 62, fill(GOLD if on else 0x22FFFFFF))
            if on:
                draw_text(c, "C", x, y + 24, 62, 0xFF8A5A10, shadow=False)
        draw_text(c, f"{n}", W / 2, 1560, 110, GOLD if n >= 16 else WHITE, outline=8)
    elif sid == "s4":
        lock5(c, W / 2, 1150, t, clamp((lt - .6) / max(.5, d - 1.4)), target="07431")
        draw_text(c, "PIENSA UN NÚMERO DE 5 CIFRAS", W / 2, 900, 48, WHITE)
        a = ease_out(clamp((lt - d * .6) / .4))
        draw_text(c, "= 1 ENTRE 100.000", W / 2, 1420, 70, with_alpha(GOLD, a), outline=8)
    else:
        ticket(c, W / 2, 900, 1.6 + .04 * math.sin(t * 3), rot=-.05)


V4602 = dict(slug="4602_que_es_mas_probable_gordo", accent=GOLD, drone=0.02, scene=s_prob, mood="misterio", music=0.03, voices=K.VOICES,
             send="A QUIEN YA TIENE 10 DÉCIMOS", dare=("s1", "MÁNDASELO A QUIEN JUEGA", 1840),
             vote=("s2", ("GORDO", "6 SEISES"), 1, 1770), rehook=("s3", "¿Y CON UNA MONEDA?"), reveal=("s2", "LA RESPUESTA"),
             sfx=[("s2", .3, "bell", .18), ("s4", "e1.0", "click", .2)], segs=[
    dict(id="h", who="nar", say="¿Qué es más probable: que te toque el Gordo, o sacar seis seises seguidos?",
         cap="¿El *GORDO* o *6 SEISES*?", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="Con un décimo, el Gordo es uno entre cien mil: hay cien mil números.",
         cap="Uno entre | *100.000*", hold=0.4),
    dict(id="s2", who="nar", cut=True, say="Seis seises seguidos es uno entre cuarenta y seis mil: más del doble de fácil que el Gordo.",
         cap="6 seises: | *EL DOBLE DE FÁCIL*", hold=0.2),
    dict(id="s3", who="nar", cut=True, say="Con una moneda, el Gordo es como sacar entre dieciséis y diecisiete caras seguidas.",
         cap="*16 o 17 CARAS* | seguidas", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Y lo más exacto: es como adivinar a la primera un número de cinco cifras que piensa tu amigo.",
         cap="Adivinar *5 CIFRAS* | a la primera", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Comenta tu número de cinco cifras, y mándaselo a quien ya tiene diez décimos.",
         cap="Comenta tu *NÚMERO* | de 5 cifras"),
])


def ov_prob(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s1" and lt > 2.0:
        K.tag(c, W / 2, 1840, "SORTEO 22/12/2026 · 400.000 € AL DÉCIMO", lt - 2.0, accent=WHITE, size=28)
    if sid == "s3" and lt > 2.0:
        K.tag(c, W / 2, 1840, "2¹⁶ = 65.536 · 2¹⁷ = 131.072", lt - 2.0, accent=WHITE, size=30)


# ============================ 4604 ADIVINA LA PELI DE NAVIDAD CON EMOJIS (motor v49: rebus)
PELIS = [("🏠👦🎄", "SOLO EN CASA"), ("🟢😠🎄", "EL GRINCH"), ("🚂🎫🎅", "POLAR EXPRESS"), ("💀🎃🎄", "PESADILLA ANTES DE NAVIDAD")]
assert len({p[1] for p in PELIS}) == 4


def split_emoji(s):
    out = []
    for ch in s:
        if ch == "️" and out:
            out[-1] += ch
        else:
            out.append(ch)
    return out


def marquee(c, x, y, w, h, txt, t, a=1.0, size=64):
    """v49: cartel de cine con bombillas que corren (para la solución)."""
    rect(c, x - w / 2, y - h / 2, w, h, with_alpha(0xFF7A0F1E, a), 26)
    rect(c, x - w / 2 + 18, y - h / 2 + 18, w - 36, h - 36, with_alpha(0xFF0B0D14, a), 16)
    nb = int((2 * w + 2 * h) / 46)
    for i in range(nb):
        u = i / nb * (2 * w + 2 * h)
        if u < w: px, py = x - w / 2 + u, y - h / 2 + 9
        elif u < w + h: px, py = x + w / 2 - 9, y - h / 2 + (u - w)
        elif u < 2 * w + h: px, py = x + w / 2 - (u - w - h), y + h / 2 - 9
        else: px, py = x - w / 2 + 9, y + h / 2 - (u - 2 * w - h)
        on = (i + int(t * 10)) % 3 == 0
        c.drawCircle(px, py, 7, fill(with_alpha(0xFFFFE9A0 if on else 0xFF6B4A1A, a)))
    draw_text(c, txt, x, y + size * .35, size, with_alpha(GOLD, a), shadow=False)


def rebus(c, em3, t, lt, y=1080, a=1.0):
    """v49: fichas de emoji que caen con rebote una a una."""
    ems = split_emoji(em3)
    for i, e in enumerate(ems):
        k = clamp((lt - .15 * i) / .45)
        yy = y - 500 * (1 - K.ease_back(k, 1.8)) + 8 * math.sin(t * 3 + i)
        x = W / 2 + (i - (len(ems) - 1) / 2) * 300
        rect(c, x - 125, yy - 125, 250, 250, with_alpha(0x2EFFFFFF, a * k), 40)
        K.emoji(c, e, x, yy, 190, alpha=a * k)


def ring(c, x, y, r, frac, col):
    c.drawCircle(x, y, r, fill(0xCC0B0D14))
    c.drawArc(skia.Rect.MakeXYWH(x - r + 8, y - r + 8, 2 * r - 16, 2 * r - 16), -90, -360 * clamp(frac), False, stroke(col, 12))


LV = {"h": 0, "s1": 0, "s2": 1, "s3": 2, "s4": 3, "cta": 3}


def s_pelis(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF14123A, 0xFF05040F)
    stars(c, t, 60, 8, 900, .4)
    snow(c, t, 40, 21, .3)
    li = LV[sid]
    em3, title = PELIS[li]
    if sid == "h":
        rebus(c, em3, t, 1.0)
        draw_text(c, "¿QUÉ PELI ES?", W / 2, 1420, 80, GOLD, outline=8)
        draw_text(c, "4 PELIS · 3 SEGUNDOS CADA UNA", W / 2, 1520, 40, WHITE, shadow=False)
        return
    if sid != "cta":
        draw_text(c, f"PELI {li + 1} DE 4", W / 2, 760, 50, GOLD)
    if sid in ("s1", "s2", "s3", "s4"):
        rebus(c, em3, t, lt)
        tr = d - 1.2  # solución en el último 1,2 s del segmento
        if lt < tr:
            left = clamp((tr - lt) / max(1, tr - .4))
            secs = math.ceil(left * 3)
            ring(c, W / 2, 1480, 80, left, GOLD if secs > 1 else RED)
            draw_text(c, str(secs), W / 2, 1512, 90, WHITE, shadow=False)
        else:
            a = ease_out(clamp((lt - tr) / .3))
            marquee(c, W / 2, 1480, W - 140, 170, title, t, a=a, size=58 if len(title) > 16 else 74)
    else:
        marquee(c, W / 2, 900, W - 140, 170, "¿CUÁNTAS ACERTASTE?", t, size=62)
        return
    # marcador lateral: pelis ya resueltas
    done = li + (1 if sid == "cta" else 0)
    for i in range(4):
        col = GOLD if i < done else 0x33FFFFFF
        c.drawCircle(W / 2 - 120 + i * 80, 850, 18, fill(col))


V4604 = dict(slug="4604_adivina_peli_navidad_emojis", accent=GOLD, drone=0.02, scene=s_pelis, mood="luz", music=0.035, voices=K.VOICES,
             send="A TU GRUPO DE AMIGOS", rehook=("s4", "LA ÚLTIMA CASI NADIE LA SACA"),
             sfx=[("s1", "e2.3", "bell", .15), ("s2", "e2.3", "bell", .15), ("s3", "e2.3", "bell", .15), ("s4", "e2.6", "bell", .15)], segs=[
    dict(id="h", who="nar", say="Cuatro películas de Navidad en emojis. ¿Las sacas todas?",
         cap="Adivina la *PELI* en emojis", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="Primera película, para calentar: seguro que la has visto.",
         cap="Peli 1: | *FÁCIL*", hold=2.4),
    dict(id="s2", who="nar", cut=True, say="Segunda: alguien muy verde que odia la Navidad.",
         cap="Peli 2: | *¿QUIÉN ES?*", hold=2.4),
    dict(id="s3", who="nar", cut=True, say="Tercera: un tren que sale en Nochebuena.",
         cap="Peli 3: | *EL TREN*", hold=2.4),
    dict(id="s4", who="nar", cut=True, say="La cuarta es la difícil: mezcla Halloween con la Navidad.",
         cap="Peli 4: | *LA DIFÍCIL*", hold=2.8),
    dict(id="cta", who="nar", cut=True, say="Comenta cuántas acertaste, y mándaselo a tu grupo de amigos.",
         cap="¿Cuántas *ACERTASTE*? | *COMENTA*"),
])


def ov_pelis(c, t, P):
    pass


VIDEOS = {"4601": V4601, "4602": V4602, "4604": V4604}
OVS = {"4601": ov_short, "4602": ov_prob, "4604": ov_pelis}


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
        raise SystemExit
    if arg == "dur":
        for k, V in VIDEOS.items():
            P = K.plan(V); tot = P["total"]
            print(k, round(tot, 1), "AVISO: >28 s, recorta" if tot > 28 else "ok", {kk: round(v[0], 1) for kk, v in P["tl"].items()}); K.hook_lint(V)
        raise SystemExit
    keys = list(VIDEOS) if arg == "all" else arg.split(",")
    pv = "auto" if len(sys.argv) > 2 else None
    for k in keys:
        K.run(VIDEOS[k], make_scene(k, VIDEOS[k]), OUT, preview=pv)
