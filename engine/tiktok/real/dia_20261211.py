"""Producción 11/12/2026 — RETO 10.000, día 12 (viernes). Todo 2D. Voz: core.VOICES (= supertonicR:5, ganadora del A/B del 04/12).
MEJORA DEL DÍA (motor v52): `country_shape()` = SILUETAS DE PAÍSES reales (GeoJSON de johan/world.geo.json, Natural Earth simplificado,
  guardado en real/siluetas.json) con proyección equirectangular corregida por cos(lat), encaje automático en una caja y animación de
  aparición; sirve para quizzes de mapas ('adivina el país'), comparaciones de tamaño y mapas animados. Y en la CIUDAD: METEORS
  (lluvia de estrellas fugaces con estela, v3d/ciudad.js).
  4901 EXPLOTAR · TOP 5 '¿qué animal es MÁS FUERTE?' en veces su peso (PopSci 22/08/2023: hormiga cortadora 50 · Phys.org: hormiga
       tejedora verde 'more than 100' · QMUL 24/03/2010, Knell y Simmons, Proc R Soc B: escarabajo pelotero Onthophagus taurus 1.141 ·
       Phys.org: ácaro del musgo Archegozetes longisetosus, agarre de 1.180 · Phys.org: cuello de la hormiga de montículo 'up to 5,000').
       Tú: récord de arrancada de Lasha Talakhadze ≈ 1,25 veces su peso (Phys.org). 70 kg × 1.141 = 80 t (cálculo propio).
       Descartado el escarabajo rinoceronte (80× en PopSci frente a 850× en SciAm: fuentes en conflicto).
  4902 EXPLORAR · LOTERÍA: ¿en qué número acaba más veces el Gordo? (RTVC 21/11/2026, 215 sorteos: 5 = 32 veces, 4 y 6 = 27, 1 = 8,
       la que menos; Público 2022 e Infobae 2024 coinciden en 5 = 32 y 1 = 8). 15 terminaciones de dos cifras sin Gordo (10, 21, 43…
       en las tres fuentes). Se dice que es casualidad: todos los números tienen la misma probabilidad. Voto 1 / 5 / 7.
  4903 EXPLOTAR · TEST DE MEMORIA NIVEL 3 (prometido el 10/12): 3 s, tablero 5×4, ¿cuántos regalos? (6) y la difícil (arriba a la derecha).
  4904 EXPLORAR · ADIVINA EL PAÍS POR SU SILUETA (formato nuevo): Italia, Japón, Islandia y, el 'imposible', Portugal."""
import math, sys, random, json, os
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, vgrad, stars, snow
from dia_20261210 import ring, memory_board2
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB18CFF; COPPER = 0xFFC8743A


# ============================ 4901 ranking: ¿qué animal es MÁS FUERTE? (veces su peso)
YOU = 1.25
RANK = [(5, "🐜", "HORMIGA CORTADORA", 50, "50"), (4, "🐜", "HORMIGA TEJEDORA", 100, "+100"),
        (3, "🪲", "ESCARABAJO PELOTERO", 1141, "1.141"), (2, "🕷", "ÁCARO DEL MUSGO", 1180, "1.180"),
        (1, "🐜", "CUELLO DE HORMIGA", 5000, "5.000")]
assert [r[3] for r in RANK] == sorted(r[3] for r in RANK)
assert round(70 * 1141 / 1000) == 80
LMAX = math.log10(5000)


def barw(v):
    return (W - 560) * max(.03, math.log10(max(1.0, v)) / LMAX)


def rank_reveal(sid, lt, d):
    if sid == "h":
        return 0, None
    if sid == "s1":
        return (1, lt - .5) if lt < d * .5 else (2, lt - d * .5)
    return {"s2": (3, lt - .5), "s3": (4, lt - .5), "s4": (5, lt - .5)}.get(sid, (5, 9))


def barbell(c, x, y, s, t):
    lift = abs(math.sin(t * 2.4)) * 40 * s
    yy = y - lift
    rect(c, x - 260 * s, yy - 8 * s, 520 * s, 16 * s, 0xFFB8C2CC, 8 * s)
    for side in (-1, 1):
        for k, (w_, h_) in enumerate(((44, 190), (36, 150))):
            xx = x + side * (200 + k * 46) * s
            rect(c, xx - w_ * s / 2, yy - h_ * s / 2, w_ * s, h_ * s, 0xFF2A2F3A if k == 0 else 0xFF3A4150, 10 * s)


def s_strong(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF231A10, 0xFF080604)
    for i in range(24):
        r = random.Random(i)
        x = r.uniform(0, W); y = (r.uniform(0, H) + t * r.uniform(10, 40)) % H
        c.drawCircle(x, y, r.uniform(2, 5), fill(0x33FFC23A))
    if sid == "h":
        K.glow(c, W / 2, 1150, 380, GOLD, .3)
        barbell(c, W / 2, 1080, 1.0, t)
        K.emoji(c, "🪲", W / 2, 1230 + 6 * math.sin(t * 5), 230)
        draw_text(c, "TÚ: x1,25", W / 2, 1520, 76, WHITE, outline=10)
        draw_text(c, "¿Y ÉL?", W / 2, 1640, 110, GOLD, outline=10)
        return
    n, la = rank_reveal(sid, lt, d)
    y0 = 800
    rect(c, 60, y0 - 50, W - 120, 100, 0x2AFFFFFF, 22)
    K.emoji(c, "💪", 140, y0, 70)
    draw_text(c, "TÚ", 220, y0 + 14, 36, WHITE, align="left", shadow=False)
    rect(c, 300, y0 - 8, 14, 20, 0xFFAAB4C0, 10)
    draw_text(c, "x1,25", W - 85, y0 + 14, 40, 0xFFAAB4C0, align="right", shadow=False)
    for i, (pos, em, name, v, lab) in enumerate(RANK):
        y = 940 + (pos - 1) * 150
        shown = i < n
        rect(c, 60, y - 62, W - 120, 124, 0x22FFFFFF if not shown else 0x3DFFFFFF, 24)
        draw_text(c, f"{pos}", 115, y + 22, 64, GOLD if pos == 1 else WHITE)
        if shown:
            k = 1.0 if (i < n - 1 or la is None) else ease_out(clamp(la / .5))
            K.emoji(c, em, 230, y, 96 * (.5 + .5 * k), alpha=k)
            draw_text(c, name, 300, y - 10, 32, WHITE, align="left", shadow=False)
            rect(c, 300, y + 18, W - 560, 20, 0x33FFFFFF, 10)
            rect(c, 300, y + 18, barw(v) * k, 20, GREEN if pos > 1 else RED, 10)
            draw_text(c, f"x{lab}", W - 85, y + 30, 44, GOLD if pos == 1 else GREEN, align="right", shadow=False)
        else:
            draw_text(c, "?", 230, y + 22, 72, 0x66FFFFFF, shadow=False)
    draw_text(c, "VECES SU PROPIO PESO", W / 2, 1720, 30, 0x99FFFFFF, shadow=False)
    if la is not None and 0 <= la < 1.6 and n > 0:
        pos, em, name, v, lab = RANK[n - 1]
        a = 1 - ease_io((la - 1.0) / .6)
        s = K.ease_back(clamp(la / .35), 2.2)
        c.drawPaint(skia.Paint(Color=with_alpha(0xFF000000, .55 * a)))
        K.glow(c, W / 2, 1180, 300, GOLD if pos == 1 else GREEN, .7 * a)
        K.emoji(c, em, W / 2, 1120 + 6 * math.sin(t * 8), 340 * s, alpha=a)
        draw_text(c, f"x{lab}", W / 2, 1450, 140 * s, GOLD if pos == 1 else GREEN, alpha=a, outline=12)


V4901 = dict(slug="4901_top5_animal_mas_fuerte", accent=GOLD, drone=0.02, scene=s_strong, mood="epico", music=0.035, voices=K.VOICES,
             send="A QUIEN VA AL GIMNASIO", dare=("s2", "MÁNDASELO A QUIEN VA AL GYM", 1840),
             rehook=("s3", "EL Nº 2 ES DIMINUTO"), reveal=("s4", "EL Nº 1"),
             sfx=[("s1", .5, "click", .2), ("s2", .5, "click", .2), ("s3", .5, "click", .2), ("s4", .5, "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿Qué animal es el más fuerte del mundo? Te lo digo en veces su propio peso.",
         cap="¿Quién es el *MÁS FUERTE*?", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="Cinco: la hormiga cortadora, cincuenta veces su peso. Cuatro: la hormiga tejedora, más de cien.",
         cap="Cortadora *x50* | Tejedora *x100*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Tres: el escarabajo pelotero arrastra mil ciento cuarenta y una veces su peso.",
         cap="3. Escarabajo: *x1.141*", hold=0.2),
    dict(id="s3", who="nar", cut=True, say="Con tus setenta kilos, serían ochenta toneladas. El dos, un ácaro diminuto: mil ciento ochenta.",
         cap="Tú: *80 TONELADAS* | 2. Ácaro: *x1.180*", hold=0.25),
    dict(id="s4", who="nar", cut=True, say="Y el uno vuelve a ser una hormiga: su cuello aguanta hasta cinco mil veces su peso.",
         cap="1. *CUELLO DE HORMIGA*: | x5.000", hold=0.35),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a ese amigo que presume de gimnasio, a ver qué te dice.",
         cap="Mándaselo a quien | presume de *GIMNASIO*"),
])


def ov_strong(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s2" and lt > 2.2:
        K.tag(c, W / 2, 1840, "KNELL Y SIMMONS · PROC R SOC B 2010", lt - 2.2, accent=WHITE, size=28)
    if sid == "s4" and lt > 2.4:
        K.tag(c, W / 2, 1840, "PHYS.ORG · POPSCI 2023", lt - 2.4, accent=WHITE, size=28)


# ============================ 4902 LOTERÍA: ¿en qué acaba más veces el Gordo?
ENDS = {5: 32, 4: 27, 6: 27, 8: 25, 0: 24, 7: 22, 3: 21, 9: 16, 2: 14, 1: 8}   # RTVC 21/11/2026 (aprox.: suman 216 de 215)
assert max(ENDS, key=ENDS.get) == 5 and min(ENDS, key=ENDS.get) == 1 and ENDS[5] == 32 and ENDS[1] == 8
NEVER = ["10", "21", "43", "78"]


def ball(c, x, y, r, txt, col=0xFFFFE9A8, a=1.0, rot=0.0):
    c.drawCircle(x, y, r, fill(with_alpha(0xFF8A6A1A, a)))
    c.drawCircle(x - r * .12, y - r * .12, r * .9, fill(with_alpha(col, a)))
    c.drawCircle(x - r * .35, y - r * .4, r * .22, fill(with_alpha(0xAAFFFFFF, a)))
    c.save(); c.translate(x, y); c.rotate(rot)
    draw_text(c, txt, 0, r * .36, r * 1.0, with_alpha(0xFF5A3A0A, a), shadow=False)
    c.restore()


def drum(c, t, x, y, R=300, n=18, a=1.0):
    c.drawCircle(x, y, R, stroke(with_alpha(GOLD, a), 14))
    for k in range(8):
        ang = t * 2.2 + k * math.pi / 4
        c.drawLine(x, y, x + R * math.cos(ang), y + R * math.sin(ang), stroke(with_alpha(0x66FFC23A, a), 5))
    for i in range(n):
        r_ = random.Random(i)
        ang = t * (1.4 + r_.uniform(0, 1.2)) + r_.uniform(0, 6.28)
        rr = R * (.35 + .5 * r_.random())
        ball(c, x + rr * math.cos(ang), y + rr * math.sin(ang) * .9 + 40, 44, str(r_.randint(0, 9)), a=a, rot=ang * 20)


def digit_bars(c, t, k=1.0, hl=None, x0=110, base=1620, top=880):
    order = list(range(10))
    bw = (W - 2 * x0) / 10
    for d_ in order:
        v = ENDS[d_]
        hh = (base - top) * v / 32 * k
        x = x0 + d_ * bw
        col = GOLD if d_ == hl else (RED if d_ == 1 and hl == 1 else 0xFF6C7A8C)
        if hl == "all":
            col = GOLD if d_ == 5 else (RED if d_ == 1 else 0xFF6C7A8C)
        rect(c, x + 10, base - hh, bw - 20, hh, col, 10)
        ball(c, x + bw / 2, base + 60, 38, str(d_))
        if (hl == "all" and d_ in (5, 1)) or d_ == hl:
            draw_text(c, str(v), x + bw / 2, base - hh - 24, 60, WHITE, outline=8)


def s_gordo_end(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF2A1A06, 0xFF090502)
    snow(c, t, 30, 5, .2)
    if sid == "h":
        drum(c, t, W / 2, 1150, 330)
        draw_text(c, "VOTA AQUÍ ABAJO", W / 2, 1640, 70, GOLD, outline=10)
        return
    if sid == "s1":
        k = ease_out(clamp(lt / max(1, d - .4)))
        drum(c, t, W / 2, 1150, 300, a=1 - .7 * k)
        draw_text(c, "DESDE 1812", W / 2, 1180, 120 * (.6 + .4 * k), GOLD, alpha=k, outline=10)
        return
    if sid == "s2":
        k = ease_io(clamp((lt - .2) / max(1, d - 1)))
        digit_bars(c, t, k, hl=5 if k > .9 else None)
        if k > .9:
            ball(c, 110 + 5 * (W - 220) / 10 + (W - 220) / 20, 790 + 10 * math.sin(t * 5), 70, "5")
        return
    if sid == "s3":
        digit_bars(c, t, 1.0, hl="all")
        p = .5 + .5 * math.sin(t * 6)
        x = 110 + 1 * (W - 220) / 10 + (W - 220) / 20
        c.drawCircle(x, 1680, 70, stroke(with_alpha(RED, .5 + .5 * p), 10))
        draw_text(c, "LA QUE MENOS", W / 2, 800, 70, RED, outline=8)
        return
    if sid == "s4":
        draw_text(c, "NUNCA HA TOCADO", W / 2, 820, 76, WHITE, outline=8)
        draw_text(c, "EN 15 FINALES", W / 2, 920, 76, GOLD, outline=8)
        for i, e in enumerate(NEVER):
            x = W / 2 + (i - 1.5) * 230
            k = ease_out(clamp((lt - .3 - i * .3) / .4))
            ball(c, x, 1180, 95 * (.4 + .6 * k), e, col=0xFFE8E8E8, a=k)
            if k > .5:
                c.drawLine(x - 80, 1100, x + 80, 1260, stroke(0x99FF2D3F, 7)); c.drawLine(x + 80, 1100, x - 80, 1260, stroke(0x99FF2D3F, 7))
        draw_text(c, "…Y ES PURA CASUALIDAD", W / 2, 1460, 58, WHITE, outline=8)
        return
    drum(c, t, W / 2, 1150, 300)


V4902 = dict(slug="4902_gordo_terminacion", accent=GOLD, drone=0.02, scene=s_gordo_end, mood="epico", music=0.035, voices=K.VOICES,
             send="A QUIEN YA TIENE EL DÉCIMO", dare=("s4", "MÁNDASELO A QUIEN JUEGA", 1840),
             rehook=("s3", "Y LA QUE MENOS…"), vote=("s2", ("1", "5", "7"), 1, 1770),
             sfx=[("s1", .3, "bubble", .18), ("s2", .4, "tick", .18), ("s3", .4, "click", .2), ("s4", .4, "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿En qué número acaba más veces el Gordo de Navidad? Vota: uno, cinco o siete.",
         cap="¿En qué *ACABA* el Gordo?", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="Llevamos doscientos quince sorteos, y hay un número que se repite muchísimo.",
         cap="*215* sorteos", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Es el cinco: el Gordo ha acabado en cinco treinta y dos veces. Detrás, el cuatro y el seis.",
         cap="El *5*: *32 VECES*", hold=0.4),
    dict(id="s3", who="nar", cut=True, say="Y la que menos es el uno: solo ocho veces en toda la historia.",
         cap="El *1*: solo *8*", hold=0.4),
    dict(id="s4", who="nar", cut=True, say="Y hay quince finales de dos cifras sin Gordo, como el diez. Es pura casualidad.",
         cap="*15* finales sin Gordo", hold=0.4),
    dict(id="cta", who="nar", cut=True, say="Comenta en qué acaba tu décimo, y mándaselo a quien todavía no lo ha comprado.",
         cap="¿En qué acaba *TU DÉCIMO*? | Comenta"),
])


def ov_gordo_end(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s2" and lt > 2.0:
        K.tag(c, W / 2, 1840, "RTVC 21/11/2026 · SORTEO 22/12", lt - 2.0, accent=WHITE, size=28)


# ============================ 4903 TEST DE MEMORIA NIVEL 3 (5×4, 3 s)
BOARD3 = ["🍬", "🎄", "🎁", "🔔", "⛄",
          "🎁", "🧦", "⭐", "🎁", "🍪",
          "🦌", "🎁", "🔔", "🍬", "🎄",
          "⭐", "🧦", "🎁", "🍪", "🎁"]
GIFTS = [i for i, e in enumerate(BOARD3) if e == "🎁"]
assert len(BOARD3) == 20 and len(GIFTS) == 6 and BOARD3[4] == "⛄" and BOARD3.count("⛄") == 1
MEM_SECS = 3.0


def s_memo3(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF1A0F2E, 0xFF06040D)
    snow(c, t, 40, 9, .3)
    kw = dict(cols=5, y0=780, h=860, col=0xFF2E1B3B)
    if sid == "h":
        memory_board2(c, t, BOARD3, **kw)
        rect(c, 80, 780, W - 160, 860, 0x99000000, 30)
        draw_text(c, "NIVEL 3", W / 2, 960, 110, GOLD, outline=12)
        ring(c, W / 2, 1230, 150, 1.0, RED)
        draw_text(c, "3", W / 2, 1275, 150, WHITE, shadow=False)
        draw_text(c, "SEGUNDOS", W / 2, 1480, 60, RED, outline=8)
        draw_text(c, "20 OBJETOS", W / 2, 1600, 84, WHITE, outline=10)
        return
    if sid == "s1":
        memory_board2(c, t, BOARD3, **kw)
        tv = d - (MEM_SECS + .2)
        left = clamp(1 - (lt - tv) / MEM_SECS) if lt > tv else 1.0
        ring(c, W / 2, 1760, 80, left, GOLD if left > .3 else RED)
        draw_text(c, str(max(0, math.ceil(left * MEM_SECS))), W / 2, 1792, 90, WHITE, shadow=False)
        return
    if sid == "s2":
        memory_board2(c, t, BOARD3, cover=1.0, **kw)
        draw_text(c, "¿CUÁNTOS", W / 2, 1000, 90, WHITE, outline=10)
        K.emoji(c, "🎁", W / 2, 1190 + 8 * math.sin(t * 4), 170)
        draw_text(c, "HABÍA?", W / 2, 1400, 90, WHITE, outline=10)
        for i, o in enumerate(("5", "6", "7")):
            x = W / 2 + (i - 1) * 250
            rect(c, x - 95, 1480, 190, 130, 0xFF1B2030, 28)
            draw_text(c, o, x, 1575, 96, GOLD, shadow=False)
        return
    if sid == "s3":
        up = 1 - ease_out(clamp(lt / .6))
        memory_board2(c, t, BOARD3, hl=GIFTS, hl_k=clamp((lt - .6) / max(.5, d - 1.6)), cover=up, **kw)
        return
    if sid == "s4":
        cell = memory_board2(c, t, BOARD3, cover=1.0, **kw)
        draw_text(c, "LA DIFÍCIL:", W / 2, 1060, 80, GOLD, outline=8)
        draw_text(c, "¿QUÉ HABÍA AQUÍ?", W / 2, 1170, 76, WHITE, outline=8)
        x, y = cell(4)
        p = .5 + .5 * math.sin(t * 6)
        rect(c, x - 85, y - 85, 170, 170, with_alpha(GOLD, .25 + .25 * p), 24)
        draw_text(c, "?", x, y + 40, 130, WHITE, outline=10)
        return
    memory_board2(c, t, BOARD3, cover=1.0, **kw)
    draw_text(c, "MAÑANA", W / 2, 880, 80, WHITE, outline=10)
    draw_text(c, "NIVEL 4", W / 2, 985, 96, GOLD, outline=10)


V4903 = dict(slug="4903_test_memoria_nivel3", accent=GOLD, drone=0.02, scene=s_memo3, mood="misterio", music=0.03, voices=K.VOICES,
             send="A QUIEN PRESUME DE MEMORIA", dare=("s2", "RETA A QUIEN PRESUME DE MEMORIA", 1840),
             rehook=("s4", "AHORA LA DIFÍCIL"), reveal=("s3", "LA RESPUESTA"),
             sfx=[("s1", f"e{0.2 + k}", "tick", .2) for k in range(3)] + [("s1", "e3.1", "bell", .18), ("s3", .7, "click", .2)], segs=[
    dict(id="h", who="nar", say="Nivel tres: veinte objetos, y solo tienes tres segundos para memorizarlos.",
         cap="*NIVEL 3*: solo *3 SEGUNDOS*", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="Mira bien todos los objetos. ¡Ya!",
         cap="*¡YA!*", hold=MEM_SECS + .2),
    dict(id="s2", who="nar", cut=True, say="Se acabó, y sin hacer trampa: ¿cuántos regalos había?",
         cap="¿Cuántos *REGALOS*?", hold=1.2),
    dict(id="s3", who="nar", cut=True, say="Había seis regalos. Si acertaste, estás entre los mejores.",
         cap="Había *6*", hold=0.4),
    dict(id="s4", who="nar", cut=True, say="Ahora la difícil: ¿qué había arriba del todo, en la esquina de la derecha?",
         cap="¿Qué había *AQUÍ*?", hold=1.0),
    dict(id="cta", who="nar", cut=True, say="Comenta tu respuesta sin volver a mirar, y sígueme: mañana sale el nivel cuatro.",
         cap="Comenta *SIN MIRAR* | mañana *NIVEL 4*"),
])


def ov_memo3(c, t, P):
    pass


# ============================ 4904 ADIVINA EL PAÍS POR SU SILUETA (motor v52: country_shape)
GEO = json.load(  # Natural Earth 1:50m (dominio público), real/siluetas.json
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "siluetas.json")))
QUIZ = [("ITA", "ITALIA", "🇮🇹", "FÁCIL"), ("JPN", "JAPÓN", "🇯🇵", "MEDIO"), ("ISL", "ISLANDIA", "🇮🇸", "DIFÍCIL"), ("PRT", "PORTUGAL", "🇵🇹", "IMPOSIBLE")]
assert all(q[0] in GEO for q in QUIZ)


def _rings(code):
    g = GEO[code]
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    rings = [p[0] for p in polys]
    area = lambda r: abs(sum(r[i][0] * r[i - 1][1] - r[i - 1][0] * r[i][1] for i in range(len(r)))) / 2
    big = max(area(r) for r in rings)
    return [r for r in rings if area(r) >= .015 * big]   # fuera islas lejanas (Azores, Madeira, Okinawa) que encogen la silueta


def country_shape(c, code, cx, cy, box_w, box_h, col, k=1.0, outline=None, wobble=0.0):
    """v52: silueta de un país (GeoJSON) encajada en una caja. Proyección equirectangular con x·cos(lat media).
    k 0–1 = escala de aparición (con rebote); `outline` = color de borde. Devuelve (ancho, alto) dibujados."""
    rings = _rings(code)
    lats = [p[1] for r in rings for p in r]; lons = [p[0] for r in rings for p in r]
    lat0 = math.radians((max(lats) + min(lats)) / 2)
    xs = [lo * math.cos(lat0) for lo in lons]
    w0, h0 = max(xs) - min(xs), max(lats) - min(lats)
    s = min(box_w / w0, box_h / h0) * k
    mx, my = (max(xs) + min(xs)) / 2, (max(lats) + min(lats)) / 2
    path = skia.Path()
    for r in rings:
        for j, (lo, la) in enumerate(r):
            x = cx + (lo * math.cos(lat0) - mx) * s; y = cy - (la - my) * s
            path.moveTo(x, y) if j == 0 else path.lineTo(x, y)
        path.close()
    c.save(); c.translate(cx, cy); c.rotate(wobble); c.translate(-cx, -cy)
    c.drawPath(path, fill(col))
    if outline:
        c.drawPath(path, stroke(outline, 6))
    c.restore()
    return w0 * s, h0 * s


def s_silueta(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF0B2236, 0xFF040A12)
    for i in range(30):  # cuadrícula de mapa que se desplaza
        x = (i * 90 + t * 20) % (W + 90) - 45
        c.drawLine(x, 700, x, 1700, stroke(0x14FFFFFF, 2))
    for j in range(12):
        y = 720 + j * 90
        c.drawLine(0, y, W, y, stroke(0x14FFFFFF, 2))
    if sid == "h":
        for i, q in enumerate(QUIZ):
            x = 290 + (i % 2) * 500; y = 960 + (i // 2) * 420
            col = 0xFFFFFFFF if i < 3 else RED
            country_shape(c, q[0], x, y, 360, 330, with_alpha(col, .92), k=1 + .03 * math.sin(t * 4 + i), wobble=2 * math.sin(t * 2 + i))
            draw_text(c, "?", x, y + 40, 120, 0xFF0B2236 if i < 3 else WHITE, shadow=False)
        draw_text(c, "¿LOS ACIERTAS?", W / 2, 1720, 84, GOLD, outline=10)
        return
    SEGQ = {"s1": (0, 0), "s2": (0, 1), "s3": (1, 0), "s4": (1, 1), "s5": (2, 0), "s6": (2, 1), "s7": (3, 0), "s8": (3, 1)}
    if sid not in SEGQ:
        for i, q in enumerate(QUIZ):
            x = 290 + (i % 2) * 500; y = 960 + (i // 2) * 420
            country_shape(c, q[0], x, y, 340, 310, GREEN if i < 3 else GOLD, outline=0xFF0B2236)
        return
    idx, is_ans = SEGQ[sid]
    code, name, flag, lvl = QUIZ[idx]
    draw_text(c, f"{idx + 1}/4 · {lvl}", W / 2, 790, 56, RED if lvl == "IMPOSIBLE" else GOLD, outline=8)
    if not is_ans:
        k = K.ease_back(clamp(lt / .45), 1.8)
        country_shape(c, code, W / 2, 1180, 760, 640, WHITE, k=k, wobble=1.5 * math.sin(t * 1.7))
        left = clamp(1 - lt / max(.5, d))
        ring(c, W / 2, 1640, 70, left, GOLD if left > .3 else RED)
        draw_text(c, str(max(0, math.ceil(left * d))), W / 2, 1668, 72, WHITE, shadow=False)
    else:
        rev = clamp(lt / .3)
        country_shape(c, code, W / 2, 1180, 760, 640, GREEN if idx < 3 else GOLD, k=1 + .05 * math.sin(t * 6), wobble=1.5 * math.sin(t * 1.7))
        s = K.ease_back(rev, 2.0)
        draw_text(c, name, W / 2, 1670, 104 * s, WHITE, outline=10)


V4904 = dict(slug="4904_adivina_pais_silueta", accent=GOLD, drone=0.02, scene=s_silueta, mood="misterio", music=0.03, voices=K.VOICES,
             send="A QUIEN PRESUME DE GEOGRAFÍA", dare=("s3", "RETA A QUIEN SABE GEOGRAFÍA", 1840),
             rehook=("s7", "EL IMPOSIBLE"), reveal=("s8", "EL ÚLTIMO"),
             sfx=[("s2", .05, "bell", .16), ("s4", .05, "bell", .16), ("s6", .05, "bell", .16), ("s8", .05, "bell", .2)], segs=[
    dict(id="h", who="nar", say="¿Reconoces estos cuatro países solo por su silueta? El último es casi imposible.",
         cap="¿Qué *PAÍS* es?", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="Empezamos fácil, con la primera.", cap="1: *FÁCIL*", hold=1.3),
    dict(id="s2", who="nar", cut=True, say="¡Es Italia, la bota!", cap="*ITALIA*", hold=0.3),
    dict(id="s3", who="nar", cut=True, say="La segunda ya cuesta un poco más.", cap="2: *MEDIO*", hold=1.3),
    dict(id="s4", who="nar", cut=True, say="¡Es Japón, claro que sí!", cap="*JAPÓN*", hold=0.3),
    dict(id="s5", who="nar", cut=True, say="Esta es difícil de verdad, piénsalo bien.", cap="3: *DIFÍCIL*", hold=1.4),
    dict(id="s6", who="nar", cut=True, say="¡Es Islandia, la isla del hielo!", cap="*ISLANDIA*", hold=0.3),
    dict(id="s7", who="nar", cut=True, say="Y la imposible, aunque la tienes al lado de casa.", cap="4: *IMPOSIBLE*", hold=1.6),
    dict(id="s8", who="nar", cut=True, say="¡Es Portugal, nuestro vecino!", cap="*PORTUGAL*", hold=0.4),
    dict(id="cta", who="nar", cut=True, say="Comenta cuántas acertaste de cuatro, y mándaselo a quien presume de geografía.",
         cap="¿Cuántas *ACERTASTE*? | Comenta de *4*"),
])


def ov_silueta(c, t, P):
    pass


VIDEOS = {"4901": V4901, "4902": V4902, "4903": V4903, "4904": V4904}
OVS = {"4901": ov_strong, "4902": ov_gordo_end, "4903": ov_memo3, "4904": ov_silueta}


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
