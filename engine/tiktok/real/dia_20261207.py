"""Producción 07/12/2026 — RETO 10.000, día 8 (lunes). Todo 2D. Voz: core.VOICES (= supertonicR:5, ganadora del A/B).
MEJORA DEL DÍA (motor v48): `find_grid()` = reto 'ENCUENTRA EL DIFERENTE' reutilizable: rejilla de emoji con UN intruso (assert de unicidad),
  aro de cuenta atrás por nivel, parpadeo suave para que no sea una imagen quieta y revelación con zoom + círculo; `level_state()` reparte niveles por segmento.
  4501 EXPLOTAR · TOP 5 de animales (único formato de vídeo con envíos fijos): '¿quién aguanta MÁS sin respirar?' (Live Science 'Which animals can hold
       their breath underwater the longest?'): elefante marino 2 h · cachalote 138 min · zifio de Cuvier 222 min (récord de mamífero, Guinness, J Exp Biol
       23/09/2020) · cocodrilo de agua dulce 402 min (amenazado) · tortuga boba ~610 min (estudio de 2007). Tú: 30–90 s (Discover Wildlife).
  4502 EXPLORAR · TEST DE LA PREGUNTA TRAMPA con voto (acertijo: no publicado en 7 días): bate y pelota de Shane Frederick (2005) en versión turrón y polvorón;
       'cerca de la mitad' de los alumnos de MIT, Princeton y Harvard fallaron (Kahneman, Pensar rápido, pensar despacio, 2011; vía Upworthy/CNBC).
  4503 EXPLOTAR · ¿QUÉ HARÍAS TÚ? (tres puertas 1,49/1k y 1.360 de alcance; céntimo 17,2 s de tiempo medio): 1 millón seguro o moneda por 3 millones.
       Kahneman y Tversky, Econometrica 1979, problema 3 (N=95): 3.000 seguros (80 %) frente a 80 % de 4.000. Kahneman, Nobel de Economía 2002.
  4504 EXPLORAR · ENCUENTRA EL DIFERENTE en 3 niveles (formato nuevo): 🌲 entre 🎄 · ☃️ entre ⛄ · un 🦌 que mira al otro lado."""
import math, sys, random
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, vgrad, stars, snow
from dia_20261205 import stick
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB18CFF; TEAL = 0xFF2DD4BF


def bubbles(c, t, n=40, seed=0):
    for i in range(n):
        r = random.Random(i + seed)
        x = r.uniform(40, W - 40); sp = r.uniform(40, 110)
        y = H - ((t * sp + r.uniform(0, H)) % (H + 100))
        c.drawCircle(x + 8 * math.sin(t * 2 + i), y, r.uniform(3, 9), stroke(0x44FFFFFF, 2))


# ============================ 4501 ranking: ¿quién aguanta MÁS sin respirar?
RANK = [(5, "🦭", "ELEFANTE MARINO", 120, "2 horas"), (4, "🐋", "CACHALOTE", 138, "2 h 18 min"), (3, "🐳", "ZIFIO DE CUVIER", 222, "3 h 42 min"),
        (2, "🐊", "COCODRILO", 402, "6 h 42 min"), (1, "🐢", "TORTUGA BOBA", 610, "≈10 horas")]
assert [r[3] for r in RANK] == sorted(r[3] for r in RANK)
assert 222 == 3 * 60 + 42 and 402 == 6 * 60 + 42 and 138 == 2 * 60 + 18
MAXY = 610


def reveal_at(sid, lt, d):
    if sid == "h":
        return 0, None
    if sid == "s1":
        return (1, lt - .5) if lt < d * .5 else (2, lt - d * .5)
    if sid == "s2":
        return 3, lt - .5
    if sid == "s3":
        return 4, lt - .5
    if sid == "s4":
        return 5, lt - .5
    return 5, 9


def stopwatch(c, x, y, r, frac, col, t):
    c.drawCircle(x, y, r, fill(0xFF0E2233))
    c.drawCircle(x, y, r, stroke(0xFFE8F1F8, 14))
    rect(c, x - 26, y - r - 50, 52, 40, 0xFFE8F1F8, 8)
    c.drawArc(skia.Rect.MakeXYWH(x - r + 24, y - r + 24, 2 * r - 48, 2 * r - 48), -90, 360 * (frac % 1), True, fill(with_alpha(col, .55)))
    a = math.radians(360 * frac - 90)
    c.drawLine(x, y, x + (r - 40) * math.cos(a), y + (r - 40) * math.sin(a), stroke(WHITE, 10))
    c.drawCircle(x, y, 14, fill(WHITE))


def s_breath(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF06304A, 0xFF020A12)
    bubbles(c, t)
    if sid == "h":
        # frame 0: cronómetro que corre a toda prisa + TÚ 1 MIN frente a ¿10 HORAS?
        cx, cy = W / 2, 1100
        K.glow(c, cx, cy, 380, CYAN, .45)
        stopwatch(c, cx, cy, 250, t * 1.5, CYAN, t)
        K.emoji(c, "🐢", cx + 250, cy + 200 + 12 * math.sin(t * 3), 210)
        draw_text(c, "TÚ: 1 MIN", W / 2, 1530, 72, WHITE)
        draw_text(c, "ELLA: ¿10 HORAS?", W / 2, 1640, 82, GOLD, outline=10)
        return
    n, la = reveal_at(sid, lt, d)
    for i, (pos, em, name, mins, lab) in enumerate(RANK):
        y = 860 + (pos - 1) * 150
        shown = i < n
        rect(c, 60, y - 62, W - 120, 124, 0x22FFFFFF if not shown else 0x3DFFFFFF, 24)
        draw_text(c, f"{pos}", 115, y + 22, 64, GOLD if pos == 1 else WHITE)
        if shown:
            k = 1.0 if (i < n - 1 or la is None) else ease_out(clamp(la / .5))
            K.emoji(c, em, 230, y, 96 * (.5 + .5 * k), alpha=k)
            draw_text(c, name, 310, y - 10, 36, WHITE, align="left", shadow=False)
            rect(c, 310, y + 18, W - 560, 20, 0x33FFFFFF, 10)
            rect(c, 310, y + 18, max(12, (W - 560) * mins / MAXY * k), 20, CYAN if pos > 1 else GOLD, 10)
            draw_text(c, lab, W - 90, y + 30, 38, GOLD if pos == 1 else CYAN, align="right", shadow=False)
        else:
            draw_text(c, "?", 230, y + 22, 72, 0x66FFFFFF, shadow=False)
    draw_text(c, "TIEMPO BAJO EL AGUA SIN RESPIRAR", W / 2, 1650, 30, 0x99FFFFFF, shadow=False)
    if la is not None and 0 <= la < 1.6 and n > 0:
        pos, em, name, mins, lab = RANK[n - 1]
        a = 1 - ease_io((la - 1.0) / .6)
        s = K.ease_back(clamp(la / .35), 2.2)
        c.drawPaint(skia.Paint(Color=with_alpha(0xFF000000, .55 * a)))
        K.glow(c, W / 2, 1180, 300, GOLD if pos == 1 else CYAN, .7 * a)
        K.emoji(c, em, W / 2, 1150, 380 * s, alpha=a)
        draw_text(c, lab, W / 2, 1450, 110 * s, GOLD if pos == 1 else CYAN, alpha=a, outline=12)
    if sid == "cta":
        a = ease_out(clamp(lt / .5))
        rect(c, 120, 1680, W - 240, 110, with_alpha(0xFF0F3A4A, a), 30)
        draw_text(c, "TÚ: ENTRE 30 Y 90 SEGUNDOS", W / 2, 1752, 44, with_alpha(WHITE, a), shadow=False)


V4501 = dict(slug="4501_top5_sin_respirar", accent=GOLD, drone=0.02, scene=s_breath, mood="misterio", music=0.035, voices=K.VOICES,
             send="A QUIEN PRESUME DE AGUANTAR", dare=("s2", "MÁNDASELO A TU AMIGO NADADOR", 1840),
             rehook=("s3", "EL Nº 2 NO ES UN PEZ"), reveal=("s4", "EL Nº 1"),
             sfx=[("s1", .5, "bubble", .2), ("s2", .5, "bubble", .2), ("s3", .5, "bubble", .2), ("s4", .5, "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿Cuánto aguantas sin respirar? El número uno aguanta unas diez horas.",
         cap="¿Quién aguanta *MÁS SIN RESPIRAR*?", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="Cinco: el elefante marino, dos horas. Cuatro: el cachalote, un poco más.",
         cap="4. Cachalote: | *2 h 18 min*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Tres: el zifio de Cuvier, una ballena que aguantó casi cuatro horas. Récord de mamífero.",
         cap="3. Zifio: | *3 h 42 min*", hold=0.2),
    dict(id="s3", who="nar", cut=True, say="El número dos es un cocodrilo de agua dulce: asustado, aguantó casi siete horas.",
         cap="2. *COCODRILO*: | casi 7 horas", hold=0.25),
    dict(id="s4", who="nar", cut=True, say="Y el número uno es la tortuga boba: midieron una inmersión de unas diez horas.",
         cap="1. *TORTUGA BOBA*: | unas 10 horas", hold=0.35),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien presume de aguantar en la piscina.",
         cap="Mándaselo a quien | *PRESUME EN LA PISCINA*"),
])


def ov_breath(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s2" and lt > 2.2:
        K.tag(c, W / 2, 1840, "GUINNESS · J EXP BIOL · 23/09/2020", lt - 2.2, accent=WHITE, size=28)
    if sid == "s4" and lt > 1.8:
        K.tag(c, W / 2, 1840, "LIVE SCIENCE · ESTUDIO DE 2007", lt - 1.8, accent=WHITE, size=28)


# ============================ 4502 la pregunta trampa: turrón y polvorón
TOTAL, DIFF = 110, 100  # céntimos
POLV = (TOTAL - DIFF) // 2; TURR = POLV + DIFF
assert POLV == 5 and TURR == 105 and TURR + POLV == TOTAL and TURR - POLV == DIFF
assert (10 + DIFF) + 10 == 120  # la respuesta rápida (10 cts) no cuadra


def turron(c, x, y, s, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rect(c, -170, -70, 340, 140, with_alpha(0xFFE9CFA0, a), 18)
    r = random.Random(4)
    for _ in range(26):  # almendras
        c.drawOval(skia.Rect.MakeXYWH(r.uniform(-150, 120), r.uniform(-55, 35), 30, 18), fill(with_alpha(0xFFB07A45, a)))
    rect(c, -170, -82, 340, 22, with_alpha(0xFFF7EEDC, a), 8)  # oblea
    rect(c, -170, 60, 340, 22, with_alpha(0xFFF7EEDC, a), 8)
    c.restore()


def polvoron(c, x, y, s, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.drawOval(skia.Rect.MakeXYWH(-90, -45, 180, 90), fill(with_alpha(0xFFD9B27A, a)))
    c.drawOval(skia.Rect.MakeXYWH(-90, -55, 180, 90), fill(with_alpha(0xFFEBCB98, a)))
    r = random.Random(7)
    for _ in range(40):
        c.drawCircle(r.uniform(-70, 70), r.uniform(-40, 20), 3, fill(with_alpha(0xFFFFFFFF, .8 * a)))
    c.restore()


def price(c, x, y, txt, col, a=1.0, s=1.0):
    rect(c, x - 130 * s, y - 50 * s, 260 * s, 100 * s, with_alpha(0xFF0B0D14, .9 * a), 22 * s)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 130 * s, y - 50 * s, 260 * s, 100 * s), 22 * s, 22 * s), stroke(with_alpha(col, a), 5))
    draw_text(c, txt, x, y + 22 * s, 64 * s, with_alpha(col, a), shadow=False)


def s_trampa(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF3A0B1A, 0xFF0D0408)
    snow(c, t, 60, 11, .4)
    if sid in ("h", "s1"):
        # el enunciado completo está en pantalla desde el frame 0 (se puede responder sin sonido)
        turron(c, W / 2 - 170, 1080 + 8 * math.sin(t * 2), 1.0, rot=-4)
        polvoron(c, W / 2 + 260, 1100 - 8 * math.sin(t * 2), 1.0, rot=6)
        draw_text(c, "+", W / 2 + 60, 1115, 90, WHITE)
        price(c, W / 2, 1300, "1,10 €", GOLD, s=1.1)
        k = 1.0 if sid == "h" else 1.0
        rect(c, 90, 1400, W - 180, 150, with_alpha(0xEE0B0D14, k), 26)
        draw_text(c, "El turrón cuesta", W / 2, 1460, 46, WHITE, shadow=False)
        draw_text(c, "1 € MÁS que el polvorón", W / 2, 1525, 50, GOLD, shadow=False)
        q = .5 + .5 * math.sin(t * 5)
        K.glow(c, W / 2 + 260, 1100, 170, CYAN, .25 + .25 * q)
        draw_text(c, "¿?", W / 2 + 260, 960, 90, CYAN)
    elif sid == "s2":
        # la respuesta rápida: 10 céntimos → no cuadra
        turron(c, W / 2 - 200, 1000, .8)
        polvoron(c, W / 2 + 240, 1010, .8)
        price(c, W / 2 - 200, 1150, "1,10 €", WHITE, s=.9)
        price(c, W / 2 + 240, 1150, "0,10 €", WHITE, s=.9)
        k = ease_out(clamp((lt - 1.2) / .4))
        price(c, W / 2, 1350, "= 1,20 €", RED, a=k, s=1.2)
        if k > .5:
            c.save(); c.translate(W / 2, 1350); c.rotate(-8)
            c.drawLine(-180, 0, 180, 0, stroke(RED, 12)); c.restore()
    elif sid in ("s3", "s4"):
        turron(c, W / 2 - 200, 1000, .8)
        polvoron(c, W / 2 + 240, 1010, .8 + .05 * math.sin(t * 4))
        k = ease_out(clamp(lt / .4)) if sid == "s3" else 1
        price(c, W / 2 - 200, 1150, "1,05 €", GREEN, a=k, s=.9)
        price(c, W / 2 + 240, 1150, "0,05 €", GREEN, a=k, s=.9)
        price(c, W / 2, 1350, "= 1,10 €", GREEN, a=k, s=1.2)
        if sid == "s4":
            a = ease_out(clamp((lt - .6) / .5))
            rect(c, 110, 1450, W - 220, 150, with_alpha(0xEE0B0D14, a), 26)
            draw_text(c, "≈ LA MITAD FALLÓ", W / 2, 1515, 58, with_alpha(GOLD, a), shadow=False)
            draw_text(c, "MIT · PRINCETON · HARVARD", W / 2, 1575, 38, with_alpha(WHITE, a), shadow=False)
    else:
        polvoron(c, W / 2, 860, 1.2 + .05 * math.sin(t * 3))
        draw_text(c, "5 CÉNTIMOS", W / 2, 1060, 96, GREEN, outline=10)


V4502 = dict(slug="4502_pregunta_trampa_polvoron", accent=GOLD, drone=0.02, scene=s_trampa, mood="misterio", music=0.03, voices=K.VOICES,
             send="A TU AMIGO EL LISTO", dare=("s1", "RETA A TU AMIGO EL LISTO", 1840),
             vote=("s3", ("10 CTS", "5 CTS"), 1, 1770), rehook=("s2", "AQUÍ FALLA CASI TODO EL MUNDO"), reveal=("s3", "LA RESPUESTA"),
             sfx=[("s2", 1.2, "click", .2), ("s3", .3, "bell", .18)], segs=[
    dict(id="h", who="nar", say="Un turrón y un polvorón cuestan un euro con diez. ¿Cuánto cuesta el polvorón?",
         cap="¿Cuánto cuesta *EL POLVORÓN*?", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="Pista: el turrón cuesta exactamente un euro más que el polvorón. Vota antes de seguir.",
         cap="El turrón: | *1 € MÁS*", hold=0.4),
    dict(id="s2", who="nar", cut=True, say="Si dices diez céntimos, el turrón costaría uno con diez, y juntos, uno con veinte.",
         cap="10 céntimos | *NO CUADRA*", hold=0.2),
    dict(id="s3", who="nar", cut=True, say="El polvorón cuesta cinco céntimos, y el turrón, un euro con cinco.",
         cap="*5 CÉNTIMOS*", hold=0.25),
    dict(id="s4", who="nar", cut=True, say="Es una pregunta trampa famosa: falló cerca de la mitad de los alumnos de Harvard.",
         cap="Falló *LA MITAD* | en Harvard", hold=0.25),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a tu amigo el listo, a ver qué contesta.",
         cap="Mándaselo a tu | *AMIGO EL LISTO*"),
])


def ov_trampa(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s4" and lt > 1.6:
        K.tag(c, W / 2, 1840, "SHANE FREDERICK 2005 · KAHNEMAN 2011", lt - 1.6, accent=WHITE, size=28)


# ============================ 4503 ¿qué harías tú? 1 millón seguro o la moneda
def coin(c, x, y, r, t, spin=True, face="?"):
    sx = abs(math.cos(t * 7)) if spin else 1.0
    c.save(); c.translate(x, y); c.scale(max(.08, sx), 1)
    c.drawCircle(0, 0, r, fill(0xFFE0A526)); c.drawCircle(0, 0, r * .82, fill(GOLD)); c.drawCircle(0, 0, r * .82, stroke(0xFFB7801A, 6))
    draw_text(c, face, 0, r * .3, r * .9, 0xFF8A5A10, shadow=False)
    c.restore()


def case(c, x, y, s, t, label="1 M€", a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -150, -100, 300, 200, with_alpha(0xFF2E2A26, a), 20)
    rect(c, -55, -135, 110, 45, 0x00000000, 12)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-55, -135, 110, 45), 12, 12), stroke(with_alpha(0xFF2E2A26, a), 14))
    rect(c, -150, -10, 300, 16, with_alpha(0xFF6B5E4E, a), 4)
    draw_text(c, label, 0, 75, 52, with_alpha(GREEN, a), shadow=False)
    c.restore()


def s_moneda(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF10213F, 0xFF050A14)
    stars(c, t, 50, 6, 900, .5)
    c.drawRect(skia.Rect.MakeXYWH(0, 1500, W, H - 1500), fill(0xFF1A2440))
    if sid == "h":
        case(c, 280, 1180, 1.05 + .03 * math.sin(t * 3), t)
        coin(c, 800, 1150 - 40 * abs(math.sin(t * 3)), 130, t)
        draw_text(c, "SEGURO", 280, 950, 68, GREEN)
        draw_text(c, "50 %: 3 M€", 800, 950, 64, GOLD)
        draw_text(c, "VS", W / 2 + 5, 1200, 90, WHITE, outline=8)
    elif sid == "s1":
        # cara: 3 millones · cruz: nada
        k = (lt * .9) % 2
        face = "€" if k < 1 else "✕"
        coin(c, W / 2, 1050 - 220 * abs(math.sin(lt * 2.2)), 160, t, face=face)
        a1 = 1 if k < 1 else .3
        draw_text(c, "CARA: 3.000.000 €", W / 2, 1380, 62, with_alpha(GOLD, a1))
        draw_text(c, "CRUZ: 0 €", W / 2, 1480, 62, with_alpha(RED, 1.3 - a1))
    elif sid == "s2":
        # valor esperado: barras 1 M frente a 1,5 M
        k = ease_out(clamp((lt - .4) / .8))
        base = 1500
        for i, (lab, v, col) in enumerate((("SEGURO", 1.0, GREEN), ("MONEDA", 1.5, GOLD))):
            x = 330 + i * 420; h = 330 * v * k
            rect(c, x - 110, base - h, 220, h, col, 16)
            draw_text(c, f"{str(v).replace('.', ',').replace(',0', '')} M€", x, base - h - 30, 60, col)
            draw_text(c, lab, x, base + 70, 46, WHITE, shadow=False)
        draw_text(c, "VALOR MEDIO", W / 2, 820, 60, WHITE)
    elif sid == "s3":
        # 8 de cada 10 eligen lo seguro (problema 3, 1979)
        draw_text(c, "EXPERIMENTO DE 1979", W / 2, 820, 54, WHITE)
        for i in range(10):
            col_ = GREEN if i < 8 else GOLD
            k = ease_out(clamp((lt - .3 - .12 * i) / .3))
            x = 160 + (i % 5) * 190; y = 1120 + (i // 5) * 330
            stick(c, x, y + 120, .45 * k + .01, t + i, mic=False, a=k)
            c.drawCircle(x, y - 150, 30 * k, fill(col_))
        draw_text(c, "8 DE CADA 10: SEGURO", W / 2, 1640, 58, GREEN)
    elif sid == "s4":
        case(c, 300, 1150, 1.0, t)
        K.emoji(c, "🧠", 780, 1120 + 10 * math.sin(t * 3), 230)
        draw_text(c, "KAHNEMAN · NOBEL 2002", W / 2, 1450, 52, GOLD)
    else:
        case(c, 280, 900, .9, t)
        coin(c, 800, 880, 120, t)


V4503 = dict(slug="4503_que_harias_millon_moneda", accent=GOLD, drone=0.02, scene=s_moneda, mood="epico", music=0.035, voices=K.VOICES,
             send="A QUIEN SE LA JUGARÍA", dare=("s1", "MÁNDASELO A QUIEN ARRIESGA", 1840),
             vote=("s2", ("SEGURO", "MONEDA"), 1, 1770), rehook=("s3", "PERO CASI NADIE LA ELIGE"), reveal=("s2", "LAS MATEMÁTICAS"),
             sfx=[("s1", .3, "tick", .2), ("s2", .4, "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿Tú qué eliges? Un millón seguro, o lanzar una moneda por tres millones.",
         cap="¿Seguro o *LA MONEDA*?", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="Si sale cara, ganas tres millones de euros. Si sale cruz, no te llevas nada.",
         cap="Cruz: | *TE VAS SIN NADA*", hold=0.5),
    dict(id="s2", who="nar", cut=True, say="Las matemáticas dicen moneda: de media vale un millón y medio, la mitad más que lo seguro.",
         cap="De media: | *1,5 MILLONES*", hold=0.2),
    dict(id="s3", who="nar", cut=True, say="Pero en un experimento de mil novecientos setenta y nueve, ocho de cada diez eligieron lo seguro.",
         cap="*8 DE CADA 10* | eligen lo seguro", hold=0.25),
    dict(id="s4", who="nar", cut=True, say="Uno de los autores, Daniel Kahneman, ganó el Nobel por explicar por qué.",
         cap="*NOBEL* | por explicarlo", hold=0.2),
    dict(id="cta", who="nar", cut=True, say="Comenta seguro o moneda, y mándaselo a quien se la jugaría.",
         cap="Comenta *SEGURO* o *MONEDA*"),
])


def ov_moneda(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s3" and lt > 2.2:
        K.tag(c, W / 2, 1840, "KAHNEMAN Y TVERSKY · ECONOMETRICA · 1979", lt - 2.2, accent=WHITE, size=26)


# ============================ 4504 ENCUENTRA EL DIFERENTE (motor v48: find_grid)
COLS, ROWS = 7, 7
GX0, GY0, GDX, GDY = 120, 820, 140, 132


def make_level(seed, base, odd, flip_odd=False):
    r = random.Random(seed)
    cells = [(i, j) for j in range(ROWS) for i in range(COLS)]
    # el intruso nunca en el borde (se ve igual de bien en el móvil) ni en la última fila (botones)
    target = r.choice([(i, j) for (i, j) in cells if 0 < i < COLS - 1 and 0 < j < ROWS - 1])
    grid = {cell: (odd if cell == target else base) for cell in cells}
    assert flip_odd or sum(1 for v in grid.values() if v == odd) == 1  # un solo intruso
    assert list(grid).count(target) == 1
    return dict(grid=grid, target=target, flip=flip_odd, base=base, odd=odd)


LEVELS = [make_level(11, "🎄", "🌲"), make_level(23, "⛄", "☃️"), make_level(37, "🦌", "🦌", flip_odd=True)]
assert len({lv["target"] for lv in LEVELS}) == 3  # cada nivel en un sitio distinto


def cell_xy(i, j):
    return GX0 + i * GDX, GY0 + j * GDY


def find_grid(c, lv, t, size=104, reveal=0.0, a=1.0):
    """Dibuja la rejilla; reveal 0–1 apaga el resto y rodea al intruso."""
    for (i, j), em in lv["grid"].items():
        x, y = cell_xy(i, j)
        odd = (i, j) == lv["target"]
        al = a * (1 - .75 * reveal if not odd else 1)
        bob = 3 * math.sin(t * 2.2 + i * .7 + j * 1.1)  # parpadeo suave: nunca una imagen quieta
        if odd and lv["flip"]:
            c.save(); c.translate(x, y + bob); c.scale(-1, 1)
            K.emoji(c, em, 0, 0, size * (1 + .25 * reveal), alpha=al); c.restore()
        else:
            K.emoji(c, em, x, y + bob, size * (1 + (.25 * reveal if odd else 0)), alpha=al)
    if reveal > 0:
        x, y = cell_xy(*lv["target"])
        c.drawCircle(x, y, 85 + 10 * math.sin(t * 8), stroke(with_alpha(RED, reveal), 12))


def ring(c, x, y, r, frac, col):
    c.drawCircle(x, y, r, fill(0xCC0B0D14))
    c.drawArc(skia.Rect.MakeXYWH(x - r + 8, y - r + 8, 2 * r - 16, 2 * r - 16), -90, -360 * clamp(frac), False, stroke(col, 12))


def level_state(sid, lt, d):
    m = {"h": 0, "s1": 0, "s2": 1, "s3": 2, "s4": 2, "cta": 2}
    li = m[sid]
    if sid in ("s1", "s2", "s3"):
        rv = ease_out(clamp((lt - (d - 1.1)) / .4))
        left = clamp((d - 1.1 - lt) / max(1, d - 1.6))
        return li, rv, left
    if sid == "h":
        return li, 0.0, 1.0
    return li, 1.0, 0.0


NAMES = ["EL PINO SIN ADORNOS", "EL MUÑECO QUE NIEVA", "EL RENO AL REVÉS"]


def s_find(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF0E2A1E, 0xFF04100B)
    snow(c, t, 50, 13, .35)
    li, rv, left = level_state(sid, lt, d)
    lv = LEVELS[li]
    rect(c, 100, 735, W - 200, 1010, 0x22FFFFFF, 30)
    find_grid(c, lv, t, reveal=rv)
    rect(c, 60, 620 + 0, W - 120, 0, 0, 0)
    draw_text(c, f"NIVEL {li + 1}", 190, 705, 46, GOLD, align="left")
    draw_text(c, NAMES[li], W - 120, 705, 38, WHITE, align="right", shadow=False)
    if sid in ("s1", "s2", "s3"):
        secs = math.ceil(left * 3) if left > 0 else 0
        ring(c, W / 2, 1810, 70, left, GOLD if secs > 1 else RED)
        draw_text(c, str(secs), W / 2, 1838, 80, WHITE, shadow=False)


V4504 = dict(slug="4504_encuentra_el_diferente", accent=GOLD, drone=0.02, scene=s_find, mood="luz", music=0.035, voices=K.VOICES,
             send="A QUIEN DICE QUE TIENE VISTA DE LINCE", rehook=("s3", "EL NIVEL 3 ES EL DIFÍCIL"),
             sfx=[("s1", "e2.0", "tick", .15), ("s2", "e2.0", "tick", .15), ("s3", "e2.0", "tick", .15),
                  ("s1", "e3.0", "bell", .15), ("s2", "e3.0", "bell", .15), ("s3", "e3.0", "bell", .15)], segs=[
    dict(id="h", who="nar", say="Tres niveles. Encuentra el diferente antes de que se acabe el tiempo.",
         cap="Encuentra *EL DIFERENTE*", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="Nivel uno: busca el árbol que no tiene adornos. Tienes tres segundos.",
         cap="Nivel 1: | *EL PINO SIN ADORNOS*", hold=2.6),
    dict(id="s2", who="nar", cut=True, say="Nivel dos: a uno de los muñecos le está nevando encima.",
         cap="Nivel 2: | *EL QUE NIEVA*", hold=2.6),
    dict(id="s3", who="nar", cut=True, say="Nivel tres, el difícil: un reno mira hacia el otro lado.",
         cap="Nivel 3: | *EL RENO AL REVÉS*", hold=3.0),
    dict(id="s4", who="nar", cut=True, say="Aquí estaba. ¿Lo viste a tiempo?",
         cap="¿Lo *VISTE*?", hold=0.2),
    dict(id="cta", who="nar", cut=True, say="Comenta en qué nivel caíste, y mándaselo a quien tiene vista de lince.",
         cap="¿En qué nivel *CAÍSTE*? | *COMENTA*"),
])


def ov_find(c, t, P):
    pass


VIDEOS = {"4501": V4501, "4502": V4502, "4503": V4503, "4504": V4504}
OVS = {"4501": ov_breath, "4502": ov_trampa, "4503": ov_moneda, "4504": ov_find}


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
