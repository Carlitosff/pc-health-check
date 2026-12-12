"""Producción 12/12/2026 — RETO 10.000, día 13 (sábado). Todo 2D salvo la ciudad. Voz: core.VOICES (= supertonicR:5).
MEJORA DEL DÍA (motor v53): `card()` = NAIPES dibujados por código (palos con trazados propios: la fuente no trae ♠♣♦) para
  trucos de cartas y experimentos con el espectador; `meteor_sky()` = cielo nocturno con lluvia de meteoros desde un radiante,
  contador en vivo y horizonte con siluetas.
  5001 EXPLOTAR · TOP 5 '¿qué animal es MÁS RÁPIDO?' (Live Science: berrendo 97 km/h; Guinness/Live Science: guepardo Sarah,
       Cincinnati 2012, 100 m en 5,95 s ≈ 100 km/h; Live Science / Royal Society Open Science 2016: murciélago rabudo brasileño
       160 km/h; Ponitz et al., PLoS One 2014: halcón peregrino 'más de 320 km/h' en picado; ScienceDaily 28/04/2014 (Pitzer
       College, Samuel Rubin): ácaro Paratarsotomus macropalpis 322 cuerpos/s ≈ persona a 1.300 mph ≈ 2.090 km/h).
       Tú: Usain Bolt 44,7 km/h (Live Science). DESCARTADOS: pez vela (110 km/h desmentido, Biology Open 2016) y el 389 del halcón.
  5002 EXPLORAR · NOTICIA DE LA SEMANA: Gemínidas (IGN: máximo el 14/12 hacia las 15 h, la noche del 13 al 14 la mejor, hasta
       150/h en el máximo, Luna al ~20 %, origen el asteroide Faetón (IRAS 1983), 35 km/s). Madrid–Barcelona ≈ 505 km en línea
       recta / 35 km/s = 14,4 s (cálculo propio).
  5003 EXPLOTAR · TEST DE MEMORIA NIVEL 4 (prometido el 11/12): 24 objetos, 2 segundos.
  5004 EXPLORAR · EXPERIMENTO CON EL ESPECTADOR: 'elige una carta y la haré desaparecer' (truco clásico de las cartas que
       cambian todas; se promete la explicación mañana = motivo para seguir)."""
import math, sys, random, json, os
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, vgrad, stars, snow
from dia_20261210 import ring, memory_board2
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB18CFF


# ============================ 5001 ranking: ¿qué animal es MÁS RÁPIDO?
YOU = 44.7
RANK = [(5, "🦌", "BERRENDO", 97, "97"), (4, "🐆", "GUEPARDO", 100, "100"),
        (3, "🦇", "MURCIÉLAGO RABUDO", 160, "160"), (2, "🦅", "HALCÓN (EN PICADO)", 320, "+320"),
        (1, "🕷", "ÁCARO (A TU TAMAÑO)", 2090, "2.090")]
assert [r[3] for r in RANK] == sorted(r[3] for r in RANK)
assert abs(1300 * 1.609 - 2090) < 10
LMAX = math.log10(2090); LMIN = math.log10(30)


def barw(v):
    return (W - 560) * max(.03, (math.log10(v) - LMIN) / (LMAX - LMIN))


def rank_reveal(sid, lt, d):
    if sid == "h":
        return 0, None
    if sid == "s1":
        return (1, lt - .5) if lt < d * .5 else (2, lt - d * .5)
    return {"s2": (3, lt - .5), "s3": (4, lt - .5), "s4": (5, lt - .5)}.get(sid, (5, 9))


def speed_lines(c, t, a=1.0):
    for i in range(40):
        r = random.Random(i)
        y = r.uniform(0, H); sp = r.uniform(900, 2200); ln = r.uniform(80, 260)
        x = W + 300 - ((t * sp + r.uniform(0, 3000)) % (W + 600))
        c.drawLine(x, y, x + ln, y, stroke(with_alpha(0x55FFFFFF, a * r.uniform(.3, 1)), r.uniform(2, 5)))


def s_fast(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF0E1A2C, 0xFF04070D)
    speed_lines(c, t, .7)
    if sid == "h":
        K.glow(c, W / 2, 1150, 380, CYAN, .3)
        K.emoji(c, "🐆", W / 2 - 40 + 30 * math.sin(t * 9), 1060, 300)
        draw_text(c, "¿ES EL MÁS RÁPIDO?", W / 2, 1400, 84, WHITE, outline=10)
        draw_text(c, "NI DE LEJOS", W / 2, 1530, 110, RED, outline=12)
        return
    n, la = rank_reveal(sid, lt, d)
    y0 = 800
    rect(c, 60, y0 - 50, W - 120, 100, 0x2AFFFFFF, 22)
    K.emoji(c, "🏃", 140, y0, 70)
    draw_text(c, "TÚ (BOLT)", 220, y0 + 14, 36, WHITE, align="left", shadow=False)
    draw_text(c, "45 km/h", W - 85, y0 + 14, 40, 0xFFAAB4C0, align="right", shadow=False)
    for i, (pos, em, name, v, lab) in enumerate(RANK):
        y = 940 + (pos - 1) * 150
        shown = i < n
        rect(c, 60, y - 62, W - 120, 124, 0x22FFFFFF if not shown else 0x3DFFFFFF, 24)
        draw_text(c, f"{pos}", 115, y + 22, 64, GOLD if pos == 1 else WHITE)
        if shown:
            k = 1.0 if (i < n - 1 or la is None) else ease_out(clamp(la / .5))
            K.emoji(c, em, 230, y, 96 * (.5 + .5 * k), alpha=k)
            draw_text(c, name, 300, y - 10, 30, WHITE, align="left", shadow=False)
            rect(c, 300, y + 18, W - 560, 20, 0x33FFFFFF, 10)
            rect(c, 300, y + 18, barw(v) * k, 20, CYAN if pos > 1 else RED, 10)
            draw_text(c, lab, W - 85, y + 30, 44, GOLD if pos == 1 else CYAN, align="right", shadow=False)
        else:
            draw_text(c, "?", 230, y + 22, 72, 0x66FFFFFF, shadow=False)
    draw_text(c, "KILÓMETROS POR HORA", W / 2, 1720, 30, 0x99FFFFFF, shadow=False)
    if la is not None and 0 <= la < 1.6 and n > 0:
        pos, em, name, v, lab = RANK[n - 1]
        a = 1 - ease_io((la - 1.0) / .6)
        s = K.ease_back(clamp(la / .35), 2.2)
        c.drawPaint(skia.Paint(Color=with_alpha(0xFF000000, .55 * a)))
        K.glow(c, W / 2, 1180, 300, GOLD if pos == 1 else CYAN, .7 * a)
        K.emoji(c, em, W / 2 + 10 * math.sin(t * 14), 1120, 340 * s, alpha=a)
        draw_text(c, f"{lab} km/h", W / 2, 1450, 120 * s, GOLD if pos == 1 else CYAN, alpha=a, outline=12)


V5001 = dict(slug="5001_top5_animal_mas_rapido", accent=CYAN, drone=0.02, scene=s_fast, mood="epico", music=0.035, voices=K.VOICES,
             send="A QUIEN SE CREE RÁPIDO", dare=("s2", "MÁNDASELO A QUIEN CORRE", 1840),
             rehook=("s3", "EL Nº 1 NO ES EL HALCÓN"), reveal=("s4", "EL Nº 1"),
             sfx=[("s1", .5, "click", .2), ("s2", .5, "click", .2), ("s3", .5, "click", .2), ("s4", .5, "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿Crees que el guepardo es el animal más rápido del mundo? Ni de lejos.",
         cap="¿El *GUEPARDO*? | *NI DE LEJOS*", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="Cinco: el berrendo, noventa y siete kilómetros por hora. Cuatro: el guepardo, unos cien.",
         cap="Berrendo *97* | Guepardo *100*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Tres: un murciélago que vuela a ciento sesenta kilómetros por hora.",
         cap="3. Murciélago: *160 km/h*", hold=0.2),
    dict(id="s3", who="nar", cut=True, say="Dos: el halcón peregrino, que en picado pasa de los trescientos veinte. Pero no es el uno.",
         cap="2. Halcón: *+320* | pero *NO ES EL 1*", hold=0.25),
    dict(id="s4", who="nar", cut=True, say="El uno es un ácaro diminuto: si fuera de tu tamaño, correría a dos mil kilómetros por hora.",
         cap="1. *UN ÁCARO*: | *2.090 km/h* a tu tamaño", hold=0.35),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a ese amigo que se cree muy rápido, y comenta qué animal pensabas tú.",
         cap="Mándaselo a quien | se cree *RÁPIDO*"),
])


def ov_fast(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s3" and lt > 2.4:
        K.tag(c, W / 2, 1840, "PONITZ ET AL. · PLOS ONE 2014", lt - 2.4, accent=WHITE, size=28)
    if sid == "s4" and lt > 2.6:
        K.tag(c, W / 2, 1840, "PITZER COLLEGE · 2014", lt - 2.6, accent=WHITE, size=28)


# ============================ 5002 NOTICIA: Gemínidas (motor v53: meteor_sky)
def meteor_sky(c, t, rate=1.0, rad=(W * .72, 520), counter=None, a=1.0):
    """v53: cielo nocturno con meteoros que salen de un radiante; `rate` = densidad; devuelve nº de meteoros vistos hasta t."""
    vgrad(c, 0xFF030614, 0xFF0B1B3A)
    stars(c, t, 140, 5, 1500)
    seen = 0
    period = .9 / max(.05, rate)
    k0 = int(t / period)
    for k in range(max(0, k0 - 6), k0 + 1):
        r = random.Random(k * 7 + 1)
        t0 = k * period + r.uniform(0, period * .5)
        lt = t - t0
        if lt < 0:
            continue
        seen += 1
        if lt > .7:
            continue
        ang = r.uniform(0, 2 * math.pi); d0 = r.uniform(80, 420); ln = r.uniform(260, 520)
        x1 = rad[0] + math.cos(ang) * (d0 + ln * lt / .7); y1 = rad[1] + math.sin(ang) * (d0 + ln * lt / .7) * .9
        x0 = rad[0] + math.cos(ang) * (d0 + ln * max(0, lt / .7 - .35)); y0 = rad[1] + math.sin(ang) * (d0 + ln * max(0, lt / .7 - .35)) * .9
        al = a * (1 - lt / .7)
        p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(x0, y0), (x1, y1)], [with_alpha(WHITE, 0), with_alpha(0xFFEAF6FF, al)]),
                       StrokeWidth=6, AntiAlias=True, StrokeCap=skia.Paint.kRound_Cap)
        c.drawLine(x0, y0, x1, y1, p)
        c.drawCircle(x1, y1, 6, fill(with_alpha(WHITE, al)))
    # horizonte con colinas y pinos
    path = skia.Path(); path.moveTo(0, H)
    for x in range(0, W + 40, 40):
        path.lineTo(x, 1560 - 60 * math.sin(x / 210) - 30 * math.sin(x / 77))
    path.lineTo(W, H); path.close()
    c.drawPath(path, fill(0xFF02040A))
    for i in range(9):
        x = 60 + i * 125 + (i % 2) * 30; yb = 1560 - 60 * math.sin(x / 210) - 30 * math.sin(x / 77)
        h_ = 90 + (i * 37) % 70
        tri = skia.Path(); tri.moveTo(x, yb - h_); tri.lineTo(x - h_ * .3, yb + 5); tri.lineTo(x + h_ * .3, yb + 5); tri.close()
        c.drawPath(tri, fill(0xFF02040A))
    return seen


def s_gemini(c, t, P, V):
    sid, lt, d = seg(P, t)
    rate = {"h": 2.2, "s1": 2.6, "s2": 1.2, "s3": 2.0, "s4": 3.0, "cta": 3.2}.get(sid, 2)
    seen = meteor_sky(c, t, rate)
    if sid == "h":
        draw_text(c, "MAÑANA POR LA NOCHE", W / 2, 820, 70, WHITE, outline=10)
        draw_text(c, "150", W / 2, 1110, 260, GOLD, outline=14)
        draw_text(c, "ESTRELLAS FUGACES / HORA", W / 2, 1220, 52, WHITE, outline=8)
        return
    if sid == "s1":
        draw_text(c, "GEMÍNIDAS", W / 2, 900, 130, CYAN, outline=12)
        rect(c, W / 2 - 230, 1000, 460, 90, 0x99000000, 30)
        K.emoji(c, "🌙", W / 2 - 160, 1045, 60)
        draw_text(c, "LUNA AL 20 %", W / 2 + 40, 1066, 50, WHITE, shadow=False)
        return
    if sid == "s2":
        k = ease_out(clamp(lt / 1.2))
        x = W / 2 + 200 - 400 * k; y = 1050 - 120 * k
        K.glow(c, x, y, 160, 0xFFFF9A3A, .6)
        for j in range(12):
            rr = random.Random(j); ox = rr.uniform(-60, 60); oy = rr.uniform(-60, 60)
            c.drawCircle(x + ox + 30 * j * k, y + oy + 10 * j * k, 6, fill(0x99FFD9A0))
        c.drawCircle(x, y, 80, fill(0xFF5A4A3A)); c.drawCircle(x - 20, y - 25, 22, fill(0xFF3E3226)); c.drawCircle(x + 28, y + 18, 16, fill(0xFF3E3226))
        draw_text(c, "ASTEROIDE FAETÓN", W / 2, 1330, 76, GOLD, outline=10)
        draw_text(c, "NO ES UN COMETA", W / 2, 840, 70, WHITE, outline=10)
        return
    if sid == "s3":
        draw_text(c, "35 km POR SEGUNDO", W / 2, 840, 80, GOLD, outline=10)
        k = clamp(lt / max(1, d - .5))
        x0, x1 = 150, W - 150
        c.drawLine(x0, 1150, x1, 1150, stroke(0x66FFFFFF, 6))
        for x, n_ in ((x0, "MADRID"), (x1, "BARCELONA")):
            c.drawCircle(x, 1150, 18, fill(WHITE)); draw_text(c, n_, x, 1240, 44, WHITE, outline=6)
        K.glow(c, lerp(x0, x1, k), 1150, 70, 0xFFEAF6FF, .9)
        draw_text(c, f"{14.4 * k:4.1f} s".replace(".", ","), W / 2, 1380, 110, CYAN, outline=10)
        return
    if sid == "s4":
        items = [("🕛", "DESPUÉS DE MEDIANOCHE"), ("🌲", "LEJOS DE LAS LUCES"), ("📵", "SIN MIRAR EL MÓVIL")]
        for i, (em, tx) in enumerate(items):
            k = ease_out(clamp((lt - i * .6) / .4))
            y = 880 + i * 190
            rect(c, 90, y - 70, W - 180, 140, with_alpha(0xCC000000, k), 30)
            K.emoji(c, em, 190, y, 90 * k, alpha=k)
            draw_text(c, tx, 270, y + 20, 50, with_alpha(WHITE, k), align="left", shadow=False)
        return
    K.emoji(c, "🌠", W / 2, 950 + 10 * math.sin(t * 3), 200)


V5002 = dict(slug="5002_geminidas_manana", accent=CYAN, drone=0.02, scene=s_gemini, mood="misterio", music=0.035, voices=K.VOICES,
             send="A QUIEN LA VERÍA CONTIGO", dare=("s3", "¿CON QUIÉN LA VERÍAS?", 1840),
             rehook=("s3", "VAN A 35 km/s"),
             sfx=[("s2", .3, "bubble", .16), ("s3", .3, "tick", .16), ("s4", .2, "click", .18), ("s4", .8, "click", .18), ("s4", 1.4, "click", .18)], segs=[
    dict(id="h", who="nar", say="Mañana por la noche pueden caer hasta ciento cincuenta estrellas fugaces por hora.",
         cap="Mañana: *150* estrellas | fugaces por hora", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="Son las Gemínidas, y esta vez la Luna casi no molesta.",
         cap="*GEMÍNIDAS* | la Luna *NO MOLESTA*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Y lo raro es que no vienen de un cometa, sino de los restos de un asteroide, Faetón.",
         cap="Vienen de un *ASTEROIDE*", hold=0.2),
    dict(id="s3", who="nar", cut=True, say="Entran en el aire a treinta y cinco kilómetros por segundo: de Madrid a Barcelona en quince segundos.",
         cap="Madrid–Barcelona | en *15 SEGUNDOS*", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="El truco: después de medianoche, lejos de las luces y sin mirar el móvil.",
         cap="Después de *MEDIANOCHE* | y *SIN MÓVIL*", hold=0.5),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a la persona con la que la verías, y mañana comenta cuántas has contado.",
         cap="Mándaselo a quien | la *VERÍAS CONTIGO*"),
])


def ov_gemini(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s1" and lt > 2.0:
        K.tag(c, W / 2, 1840, "IGN · MÁXIMO 14/12, NOCHE DEL 13 AL 14", lt - 2.0, accent=WHITE, size=28)


# ============================ 5003 TEST DE MEMORIA NIVEL 4 (6×4, 2 s)
BOARD4 = ["🔔", "🍪", "🎄", "⭐", "🔔", "🧦",
          "🎁", "🔔", "⛄", "🍬", "🎄", "⭐",
          "🍪", "🦌", "🎁", "🔔", "🧦", "🍬",
          "🐧", "⭐", "🔔", "🎄", "🎁", "🍪"]
BELLS = [i for i, e in enumerate(BOARD4) if e == "🔔"]
assert len(BOARD4) == 24 and len(BELLS) == 5 and BOARD4[18] == "🐧" and BOARD4.count("🐧") == 1
MEM_SECS = 2.0


def s_memo4(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF2E0F14, 0xFF0D0406)
    snow(c, t, 40, 9, .3)
    kw = dict(cols=6, y0=780, h=780, col=0xFF3B1B22)
    if sid == "h":
        memory_board2(c, t, BOARD4, **kw)
        rect(c, 70, 770, W - 140, 800, 0xF2140608, 30)
        draw_text(c, "NIVEL 4", W / 2, 940, 120, GOLD, outline=12)
        ring(c, W / 2, 1180, 150, 1.0, RED)
        draw_text(c, "2", W / 2, 1225, 150, WHITE, shadow=False)
        draw_text(c, "SEGUNDOS", W / 2, 1420, 60, RED, outline=8)
        draw_text(c, "24 OBJETOS", W / 2, 1530, 84, WHITE, outline=10)
        return
    if sid == "s1":
        memory_board2(c, t, BOARD4, **kw)
        tv = d - (MEM_SECS + .2)
        left = clamp(1 - (lt - tv) / MEM_SECS) if lt > tv else 1.0
        ring(c, W / 2, 1700, 80, left, GOLD if left > .3 else RED)
        draw_text(c, str(max(0, math.ceil(left * MEM_SECS))), W / 2, 1732, 90, WHITE, shadow=False)
        return
    if sid == "s2":
        memory_board2(c, t, BOARD4, cover=1.0, **kw)
        draw_text(c, "¿CUÁNTAS", W / 2, 960, 90, WHITE, outline=10)
        K.emoji(c, "🔔", W / 2, 1140 + 8 * math.sin(t * 4), 160)
        draw_text(c, "HABÍA?", W / 2, 1340, 90, WHITE, outline=10)
        for i, o in enumerate(("4", "5", "6")):
            x = W / 2 + (i - 1) * 250
            rect(c, x - 95, 1400, 190, 130, 0xFF1B2030, 28)
            draw_text(c, o, x, 1495, 96, GOLD, shadow=False)
        return
    if sid == "s3":
        up = 1 - ease_out(clamp(lt / .6))
        memory_board2(c, t, BOARD4, hl=BELLS, hl_k=clamp((lt - .6) / max(.5, d - 1.6)), cover=up, **kw)
        return
    if sid == "s4":
        cell = memory_board2(c, t, BOARD4, cover=1.0, **kw)
        draw_text(c, "LA DIFÍCIL:", W / 2, 1000, 80, GOLD, outline=8)
        draw_text(c, "¿QUÉ ANIMAL HABÍA AQUÍ?", W / 2, 1110, 64, WHITE, outline=8)
        x, y = cell(18)
        p = .5 + .5 * math.sin(t * 6)
        rect(c, x - 70, y - 70, 140, 140, with_alpha(GOLD, .25 + .25 * p), 22)
        draw_text(c, "?", x, y + 36, 110, WHITE, outline=10)
        return
    memory_board2(c, t, BOARD4, cover=1.0, **kw)
    draw_text(c, "MAÑANA", W / 2, 900, 80, WHITE, outline=10)
    draw_text(c, "NIVEL 5", W / 2, 1005, 96, GOLD, outline=10)


V5003 = dict(slug="5003_test_memoria_nivel4", accent=GOLD, drone=0.02, scene=s_memo4, mood="misterio", music=0.03, voices=K.VOICES,
             send="A QUIEN PRESUME DE MEMORIA", dare=("s2", "RETA A QUIEN PRESUME DE MEMORIA", 1840),
             rehook=("s4", "AHORA LA IMPOSIBLE"), reveal=("s3", "LA RESPUESTA"),
             sfx=[("s1", f"e{0.2 + k}", "tick", .2) for k in range(2)] + [("s1", "e2.1", "bell", .18), ("s3", .7, "click", .2)], segs=[
    dict(id="h", who="nar", say="Nivel cuatro: veinticuatro objetos, y ahora solo tienes dos segundos.",
         cap="*NIVEL 4*: solo *2 SEGUNDOS*", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="Concéntrate y mira bien. ¡Ya!",
         cap="*¡YA!*", hold=MEM_SECS + .2),
    dict(id="s2", who="nar", cut=True, say="Se acabó, y sin hacer trampa: ¿cuántas campanas había?",
         cap="¿Cuántas *CAMPANAS*?", hold=1.2),
    dict(id="s3", who="nar", cut=True, say="Había cinco campanas. Si acertaste, tienes una memoria brutal.",
         cap="Había *5*", hold=0.4),
    dict(id="s4", who="nar", cut=True, say="Y ahora la imposible: ¿qué animal había abajo del todo, en la esquina de la izquierda?",
         cap="¿Qué *ANIMAL* había aquí?", hold=1.0),
    dict(id="cta", who="nar", cut=True, say="Comenta tu respuesta sin volver a mirar, y sígueme: mañana sale el nivel cinco.",
         cap="Comenta *SIN MIRAR* | mañana *NIVEL 5*"),
])


def ov_memo4(c, t, P):
    pass


# ============================ 5004 EXPERIMENTO: 'tu carta ha desaparecido' (motor v53: card())
def suit_path(s, x, y, r):
    """Palo dibujado (la fuente no trae ♠♣♦). r = radio aproximado."""
    p = skia.Path()
    if s == "D":
        p.moveTo(x, y - r); p.lineTo(x + r * .75, y); p.lineTo(x, y + r); p.lineTo(x - r * .75, y); p.close()
    elif s in ("H", "S"):
        sg = 1 if s == "H" else -1
        p.addCircle(x - r * .48, y - sg * r * .3, r * .52); p.addCircle(x + r * .48, y - sg * r * .3, r * .52)
        tri = skia.Path(); tri.moveTo(x - r * .98, y - sg * r * .12); tri.lineTo(x + r * .98, y - sg * r * .12); tri.lineTo(x, y + sg * r); tri.close()
        p.addPath(tri)
        if s == "S":
            st = skia.Path(); st.moveTo(x, y + r * .2); st.lineTo(x + r * .35, y + r * 1.05); st.lineTo(x - r * .35, y + r * 1.05); st.close()
            p.addPath(st)
    else:
        p.addCircle(x, y - r * .5, r * .45); p.addCircle(x - r * .52, y + r * .15, r * .45); p.addCircle(x + r * .52, y + r * .15, r * .45)
        st = skia.Path(); st.moveTo(x, y); st.lineTo(x + r * .35, y + r * 1.0); st.lineTo(x - r * .35, y + r * 1.0); st.close()
        p.addPath(st)
    return p


def card(c, code, x, y, w=250, rot=0.0, a=1.0, back=False):
    """v53: naipe de póker dibujado por código (K/Q/J + palo); `back` = reverso."""
    h = w * 1.4
    c.save(); c.translate(x, y); c.rotate(rot)
    rect(c, -w / 2 + 6, -h / 2 + 10, w, h, with_alpha(0xFF000000, .45 * a), w * .08)
    if back:
        rect(c, -w / 2, -h / 2, w, h, with_alpha(0xFF8B1E2E, a), w * .08)
        rect(c, -w / 2 + 14, -h / 2 + 14, w - 28, h - 28, with_alpha(0xFFB8324A, a), w * .06)
        c.restore(); return
    rect(c, -w / 2, -h / 2, w, h, with_alpha(0xFFFDFBF5, a), w * .08)
    rk, st = code[0], code[1]
    col = with_alpha(0xFFD0142C if st in "HD" else 0xFF111111, a)
    draw_text(c, rk, -w / 2 + w * .17, -h / 2 + w * .3, w * .26, col, shadow=False)
    c.drawPath(suit_path(st, -w / 2 + w * .17, -h / 2 + w * .46, w * .08), fill(col))
    draw_text(c, rk, 0, w * .02, w * .5, col, shadow=False)
    c.drawPath(suit_path(st, 0, h * .22, w * .16), fill(col))
    c.restore()


SET_A = ["KS", "QH", "JC", "KD", "QS", "JH"]
SET_B = ["KC", "QD", "JS", "KH", "QC"]
assert not set(SET_A) & set(SET_B) and len(SET_B) == len(SET_A) - 1


def fan(c, t, cards, k=1.0, y=1180):
    n = len(cards)
    for i, cd in enumerate(cards):
        col, row = i % 3, i // 3
        x = W / 2 + (col - 1) * 300 + (75 if (n == 5 and row == 1) else 0) * (1 if col == 0 else 1)
        if n == 5 and row == 1:
            x = W / 2 + (col - .5) * 300
        yy = y - 210 + row * 420 + 8 * math.sin(t * 2 + i)
        card(c, cd, x, yy, 230 * k, rot=1.5 * math.sin(t * 1.3 + i), a=clamp(k))


def s_cards(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF0B3A24, 0xFF031409)
    for i in range(18):  # tapete con brillo que se mueve
        r = random.Random(i)
        c.drawCircle((r.uniform(0, W) + t * 30) % W, r.uniform(700, 1800), r.uniform(60, 160), fill(0x08FFFFFF))
    if sid in ("h", "s1"):
        fan(c, t, SET_A, 1.0)
        if sid == "h":
            draw_text(c, "ELIGE UNA", W / 2, 1660, 96, GOLD, outline=10)
            draw_text(c, "Y NO LA DIGAS", W / 2, 1760, 64, WHITE, outline=8)
        else:
            left = clamp(1 - lt / max(.5, d))
            ring(c, W / 2, 1700, 70, left, GOLD if left > .3 else RED)
            draw_text(c, str(max(0, math.ceil(left * d))), W / 2, 1728, 72, WHITE, shadow=False)
        return
    if sid == "s2":
        k = ease_io(clamp(lt / .8))
        for i in range(6):
            ang = t * 3 + i * math.pi / 3
            rr = 300 * (1 - k) + 60
            card(c, "KS", W / 2 + rr * math.cos(ang), 1180 + rr * math.sin(ang), 200, rot=math.degrees(ang), back=True)
        K.emoji(c, "👁", W / 2, 1180, 160 * (.6 + .4 * math.sin(t * 5) ** 2))
        draw_text(c, "PIENSA EN TU CARTA", W / 2, 1620, 70, WHITE, outline=8)
        return
    if sid in ("s3", "s4", "cta"):
        k = K.ease_back(clamp(lt / .5), 1.6) if sid == "s3" else 1.0
        fan(c, t, SET_B, k)
        if sid == "s3":
            draw_text(c, "5 CARTAS", W / 2, 1660, 90, GOLD, outline=10)
        elif sid == "s4":
            draw_text(c, "¿LA HE QUITADO?", W / 2, 1660, 90, RED, outline=10)
        return


V5004 = dict(slug="5004_carta_desaparece", accent=GOLD, drone=0.02, scene=s_cards, mood="misterio", music=0.03, voices=K.VOICES,
             send="A QUIEN NO SE LO VA A CREER", dare=("s4", "MÁNDASELO A VER SI LO PILLA", 1840),
             rehook=("s2", "CONCÉNTRATE"),
             sfx=[("s2", .2, "bubble", .18), ("s3", .1, "bell", .2)], segs=[
    dict(id="h", who="nar", say="Elige una de estas seis cartas, y no me digas cuál. Voy a hacer que desaparezca.",
         cap="Elige *UNA* | y no la digas", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="Memorízala bien, que tienes cinco segundos.",
         cap="*MEMORÍZALA*", hold=4.0),
    dict(id="s2", who="nar", cut=True, say="Ahora piensa solo en tu carta, muy fuerte, sin mirar a las otras.",
         cap="Piensa en *TU CARTA*", hold=0.6),
    dict(id="s3", who="nar", cut=True, say="Ya está. Aquí quedan cinco cartas, y la tuya ya no está.",
         cap="La tuya *YA NO ESTÁ*", hold=1.4),
    dict(id="s4", who="nar", cut=True, say="¿A que la he quitado? Dime la verdad en los comentarios.",
         cap="¿La he *QUITADO*?", hold=0.4),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a alguien a ver si lo pilla, y sígueme: mañana te explico el truco.",
         cap="Mándaselo a ver si *LO PILLA* | mañana, *EL TRUCO*"),
])


def ov_cards(c, t, P):
    pass


VIDEOS = {"5001": V5001, "5002": V5002, "5003": V5003, "5004": V5004}
OVS = {"5001": ov_fast, "5002": ov_gemini, "5003": ov_memo4, "5004": ov_cards}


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
            print(k, round(tot, 1), "AVISO: >35 s" if tot > 35 else "ok", {kk: round(v[0], 1) for kk, v in P["tl"].items()}); K.hook_lint(V)
        raise SystemExit
    keys = list(VIDEOS) if arg == "all" else arg.split(",")
    pv = "auto" if len(sys.argv) > 2 else None
    for k in keys:
        K.run(VIDEOS[k], make_scene(k, VIDEOS[k]), OUT, preview=pv)
