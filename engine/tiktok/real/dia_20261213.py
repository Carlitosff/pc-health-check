"""Producción 13/12/2026 — RETO 10.000, día 14 (domingo). Todo 2D salvo la ciudad. Voz: core.VOICES (= supertonicR:5).
MEJORA DEL DÍA (motor v54): `sol_clock()` = RELOJ DE LA PUERTA DEL SOL dibujado por código (torre, esfera con agujas reales,
  bola que baja en 7 s, destellos por campanada) + campanadas SINCRONIZADAS con el ritmo real (3 s) vía `sfx` 'eX'.
  Y `checklist()` = lista de pasos que se marcan uno a uno (para noticias útiles 'qué hacer esta noche').
  5101 EXPLOTAR · NOTICIA ÚTIL: Gemínidas ESTA NOCHE, guía en 4 pasos (IGN: máximo 14/12 ~15 h; noches 13–14 y 14–15 con alta
       actividad; hasta 150/h; radiante en Géminis, sobre el horizonte desde una hora después del anochecer; Luna ~20 % que se pone
       pronto; cielo oscuro, sin prismáticos ni telescopio, 'lo más cómodo es tumbarse y esperar a que la vista se acostumbre').
       Explota el formato con más envíos/1.000 de la semana (Gemínidas 12/12: 6 envíos en 436 de alcance = 13,8/1k).
  5102 EXPLORAR · POV/EXPERIMENTO DE NOCHEVIEJA: '¿empiezas con los cuartos?' (Libertad Digital 31/12/2019: reloj de José Rodríguez
       Losada, inaugurado el 19/11/1866; la bola tarda 7 s en caer; los cuartos son 21 s; 'entre campanada y campanada pasan tres
       segundos'). 12 campanadas = 11 huecos × 3 s = 33 s (cálculo propio). Prueba en directo: 3 campanadas al ritmo real.
  5103 EXPLOTAR · TEST DE MEMORIA NIVEL 5 (prometido el 12/12): 30 objetos, 2 segundos.
  5104 EXPLORAR · TRUCO EXPLICADO (prometido el 12/12): las 6 cartas y las 5 juntas: no quité la tuya, cambié TODAS."""
import math, sys, random
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, vgrad, stars, snow
from dia_20261210 import ring, memory_board2
from dia_20261212 import meteor_sky, card, SET_A, SET_B
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB18CFF


def checklist(c, t, items, lt, y0=860, step=190, gap=.55, done=None, x0=90):
    """v54: lista de pasos que entran uno a uno; `done` = nº de pasos ya marcados con ✓ verde."""
    for i, (em, tx) in enumerate(items):
        k = ease_out(clamp((lt - i * gap) / .4))
        if k <= 0:
            continue
        y = y0 + i * step
        ok = done is not None and i < done
        rect(c, x0, y - 72, W - 2 * x0, 144, with_alpha(0xD0101826 if not ok else 0xD0123A22, k), 30)
        K.emoji(c, em, x0 + 100, y, 88 * k, alpha=k)
        draw_text(c, tx, x0 + 180, y + 20, 48, with_alpha(WHITE, k), align="left", shadow=False)
        if ok:
            c.drawCircle(W - x0 - 70, y, 40, fill(GREEN))
            p = skia.Path(); p.moveTo(W - x0 - 90, y); p.lineTo(W - x0 - 75, y + 17); p.lineTo(W - x0 - 48, y - 16)
            c.drawPath(p, stroke(WHITE, 10))


# ============================ 5101 Gemínidas ESTA NOCHE (guía)
STEPS = [("🌑", "BUSCA UN SITIO OSCURO"), ("🛏", "TÚMBATE Y MIRA ARRIBA"), ("📵", "NADA DE MÓVIL"), ("🔭", "SIN TELESCOPIO")]


def s_tonight(c, t, P, V):
    sid, lt, d = seg(P, t)
    rate = {"h": 2.6, "s1": 2.4, "s2": 1.6, "s3": 2.0, "cta": 3.4}.get(sid, 2)
    meteor_sky(c, t, rate)
    if sid == "h":
        p = 1 + .04 * math.sin(t * 7)
        draw_text(c, "ESTA NOCHE", W / 2, 900, 130 * p, GOLD, outline=12)
        draw_text(c, "NO TE LAS PIERDAS", W / 2, 1030, 66, WHITE, outline=10)
        K.emoji(c, "🌠", W / 2, 1250 + 10 * math.sin(t * 3), 220)
        return
    if sid == "s1":
        draw_text(c, "GEMÍNIDAS", W / 2, 860, 120, CYAN, outline=12)
        draw_text(c, "HASTA 150 / HORA", W / 2, 990, 76, WHITE, outline=10)
        k = ease_out(clamp((lt - .6) / .5))
        rect(c, W / 2 - 300, 1080, 600, 110, with_alpha(0xB0000000, k), 34)
        draw_text(c, "HOY Y MAÑANA", W / 2, 1155, 62, with_alpha(GOLD, k), shadow=False)
        return
    if sid == "s2":
        # dónde: hacia arriba, lo más oscuro; Luna que se pone pronto
        k = ease_io(clamp(lt / max(1, d)))
        mx, my = lerp(W * .2, W * .05, k), lerp(1250, 1560, k)
        K.glow(c, mx, my, 90, 0xFFFFF3C4, .5 * (1 - k))
        c.drawCircle(mx, my, 40, fill(with_alpha(0xFFFFF3C4, 1 - k * .9)))
        draw_text(c, "LA LUNA SE VA PRONTO", W / 2, 880, 64, WHITE, outline=10)
        draw_text(c, "MIRA A LO MÁS OSCURO", W / 2, 990, 64, GOLD, outline=10)
        return
    if sid == "s3":
        checklist(c, t, STEPS, lt, y0=840, step=180, gap=.6, done=int(clamp((lt - .4) / max(.5, d - .8)) * 4.99))
        return
    K.emoji(c, "🌠", W / 2, 950 + 10 * math.sin(t * 3), 200)


V5101 = dict(slug="5101_geminidas_esta_noche", accent=GOLD, drone=0.02, scene=s_tonight, mood="misterio", music=0.035, voices=K.VOICES,
             send="A QUIEN LLEVAS ESTA NOCHE", dare=("s2", "¿CON QUIÉN VAS A VERLAS?", 1840),
             rehook=("s3", "4 PASOS Y LISTO"),
             sfx=[("s3", .4 + .6 * i, "click", .18) for i in range(4)], segs=[
    dict(id="h", who="nar", say="Esta noche es la buena para ver estrellas fugaces. No te la pierdas.",
         cap="*ESTA NOCHE* | es la buena", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="Las Gemínidas llegan al máximo, con hasta ciento cincuenta por hora, hoy y mañana.",
         cap="Hasta *150* por hora | *HOY Y MAÑANA*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="La Luna se esconde pronto, así que mira hacia la parte más oscura del cielo.",
         cap="Mira a lo *MÁS OSCURO*", hold=0.2),
    dict(id="s3", who="nar", cut=True, say="Busca un sitio oscuro, túmbate, olvídate del móvil y no hace falta telescopio.",
         cap="Oscuro, *TUMBADO* | y *SIN MÓVIL*", hold=0.6),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a la persona que vas a arrastrar a verlas esta noche, y mañana comenta cuántas viste.",
         cap="Mándaselo a quien | *TE LLEVAS ESTA NOCHE*"),
])


def ov_tonight(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s1" and lt > 1.8:
        K.tag(c, W / 2, 1840, "IGN · MÁXIMO 14/12 HACIA LAS 15 H", lt - 1.8, accent=WHITE, size=28)


# ============================ 5102 ¿EMPIEZAS CON LOS CUARTOS? (motor v54: sol_clock)
def sol_clock(c, t, cx=W / 2, cy=1130, s=1.0, ball=0.0, flash=0.0, hand=0.0):
    """v54: reloj de la Puerta del Sol: torrecilla con bola (ball 0 = arriba, 1 = abajo), esfera blanca con números romanos
    simplificados (marcas) y agujas en las 12 (hand = minutos antes de las 12 como fracción de vuelta), destello por campanada."""
    tw, th = 330 * s, 560 * s
    # fachada
    rect(c, cx - 420 * s, cy + 160 * s, 840 * s, 700 * s, 0xFFB5523B, 0)
    for i in range(5):
        rect(c, cx - 380 * s + i * 160 * s, cy + 260 * s, 90 * s, 180 * s, 0xFF2A1A16, 8)
    # torre
    rect(c, cx - tw / 2, cy - th / 2, tw, th, 0xFFE9E1CF, 14 * s)
    rect(c, cx - tw / 2 - 20 * s, cy - th / 2 - 30 * s, tw + 40 * s, 40 * s, 0xFFCFC4AA, 8)
    # mástil y bola
    top = cy - th / 2 - 30 * s
    c.drawLine(cx, top, cx, top - 330 * s, stroke(0xFF3A3A3A, 10 * s))
    by = top - 300 * s + 230 * s * ease_io(clamp(ball))
    K.glow(c, cx, by, 90 * s, GOLD, .5)
    c.drawCircle(cx, by, 46 * s, fill(0xFFE2B04A))
    c.drawCircle(cx - 14 * s, by - 14 * s, 14 * s, fill(0x66FFFFFF))
    # esfera
    r = 120 * s; ey = cy - 40 * s
    if flash > 0:
        K.glow(c, cx, ey, r * 2.2, 0xFFFFF0B0, .8 * flash)
    c.drawCircle(cx, ey, r + 14 * s, fill(0xFF2B2B2B))
    c.drawCircle(cx, ey, r, fill(0xFFFDFBF3))
    for k in range(12):
        a = k * math.pi / 6
        c.drawLine(cx + math.sin(a) * r * .82, ey - math.cos(a) * r * .82, cx + math.sin(a) * r * .95, ey - math.cos(a) * r * .95,
                   stroke(0xFF111111, 6 * s))
    am = -hand * 2 * math.pi; ah = am / 12
    c.drawLine(cx, ey, cx + math.sin(ah) * r * .5, ey - math.cos(ah) * r * .5, stroke(0xFF111111, 10 * s))
    c.drawLine(cx, ey, cx + math.sin(am) * r * .8, ey - math.cos(am) * r * .8, stroke(0xFF111111, 6 * s))
    c.drawCircle(cx, ey, 10 * s, fill(0xFF111111))


BELLS4 = (1.9, 4.9, 7.9)  # 3 s entre campanadas (Libertad Digital 2019); lt desde el inicio de s4


def grapes(c, t, n_left, y=1680, total=12):
    for i in range(total):
        x = W / 2 + (i - (total - 1) / 2) * 78
        if i < total - n_left:
            c.drawCircle(x, y, 10, fill(0x55FFFFFF))
        else:
            K.emoji(c, "🍇", x, y + 4 * math.sin(t * 3 + i), 70)


def s_uvas(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF0A1024, 0xFF1A0E22)
    stars(c, t, 60, 3, 900)
    snow(c, t, 25, 7, .25)
    if sid == "h":
        sol_clock(c, t, s=.9, cy=1170, hand=.02)
        rect(c, 80, 1470, W - 160, 210, 0xE0000000, 36)
        draw_text(c, "¿TE COMES LAS UVAS", W / 2, 1555, 66, WHITE, shadow=False)
        draw_text(c, "CON LOS CUARTOS?", W / 2, 1650, 78, RED, shadow=False)
        return
    if sid == "s1":
        k = clamp((lt - .3) / 2.2)
        sol_clock(c, t, s=.9, cy=1170, ball=k, hand=.02 * (1 - k))
        draw_text(c, "LA BOLA: 7 s", W / 2, 1580, 84, GOLD, outline=10)
        return
    if sid == "s2":
        # cuartos: ding-dong dobles, NO cuentan
        ph = (lt * 1.5) % 1
        sol_clock(c, t, s=.9, cy=1170, ball=1, flash=max(0, 1 - ph * 3))
        draw_text(c, "CUARTOS: 21 s", W / 2, 1560, 84, WHITE, outline=10)
        k = ease_out(clamp((lt - .8) / .4))
        rect(c, W / 2 - 250, 1620, 500, 120, with_alpha(0xF0B3121F, k), 34)
        draw_text(c, "¡NO CUENTAN!", W / 2, 1702, 70, with_alpha(WHITE, k), shadow=False)
        return
    if sid == "s3":
        sol_clock(c, t, s=.9, cy=1170, ball=1)
        draw_text(c, "12 CAMPANADAS", W / 2, 1520, 80, WHITE, outline=10)
        draw_text(c, "1 CADA 3 SEGUNDOS", W / 2, 1620, 70, GOLD, outline=10)
        return
    if sid == "s4":
        # prueba en directo: 3 campanadas reales a 3 s (BELLS4)
        hits = [b for b in BELLS4 if lt >= b]
        last = (lt - hits[-1]) if hits else 9
        sol_clock(c, t, s=.9, cy=1130, ball=1, flash=max(0, 1 - last * 2.5))
        grapes(c, t, 12 - len(hits), y=1660)
        draw_text(c, str(len(hits)) if hits else "¿LISTO?", W / 2, 1530, 120 if hits else 90, GOLD, outline=12)
        nxt = [b for b in BELLS4 if b > lt]
        if nxt and hits:
            ring(c, W - 150, 1530, 60, (nxt[0] - lt) / 3, CYAN)
        return
    sol_clock(c, t, s=.9, cy=1170, ball=1)
    grapes(c, t, 9, y=1660)


V5102 = dict(slug="5102_uvas_cuartos_campanadas", accent=RED, drone=0.02, scene=s_uvas, mood="luz", music=0.03, voices=K.VOICES,
             send="A QUIEN EMPIEZA CON LOS CUARTOS", dare=("s3", "MÁNDASELO A QUIEN SE ATRAGANTA", 1840),
             rehook=("s3", "AHORA PRUEBA TÚ"), reveal=("s4", "LA PRUEBA"),
             sfx=[("s1", 2.6, "click", .15)] + [("s2", .2 + k / 1.5, "bell", .10) for k in range(4)]
                 + [("s4", b, "bell", .22) for b in BELLS4], segs=[
    dict(id="h", who="nar", say="¿Tú te comes las uvas con los cuartos? Pues llevas años haciéndolo mal.",
         cap="¿Uvas con los *CUARTOS*? | *MAL*", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="Primero baja la bola del reloj de la Puerta del Sol, que tarda siete segundos.",
         cap="La bola: *7 SEGUNDOS*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Luego vienen los cuartos, veintiún segundos de ding dong que no cuentan para nada.",
         cap="Los cuartos: *NO CUENTAN*", hold=0.3),
    dict(id="s3", who="nar", cut=True, say="Y después, doce campanadas, con tres segundos entre una y otra. ¿Te da tiempo? Pruébalo ahora.",
         cap="*3 SEGUNDOS* por uva | ¿te da tiempo?", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Una uva con cada campanada.",
         cap="*UNA UVA* por campanada", hold=6.9),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien siempre empieza con los cuartos, y comenta si te dio tiempo.",
         cap="Mándaselo a quien | empieza con los *CUARTOS*"),
])


def ov_uvas(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s1" and lt > 1.0:
        K.tag(c, W / 2, 1840, "RELOJ DE J. RODRÍGUEZ LOSADA · 1866", lt - 1.0, accent=WHITE, size=28)


# ============================ 5103 TEST DE MEMORIA NIVEL 5 (6×5, 2 s)
BOARD5 = ["🎁", "⭐", "🦌", "🍪", "🎁", "🔔",
          "🎄", "🧦", "🎁", "⛄", "🍬", "⭐",
          "🔔", "🎄", "🍪", "🎅", "🎁", "🧦",
          "⭐", "🍬", "🎄", "🔔", "🦌", "🍪",
          "🧦", "🎁", "⭐", "🍬", "🎄", "🔔"]
GIFTS = [i for i, e in enumerate(BOARD5) if e == "🎁"]
assert len(BOARD5) == 30 and len(GIFTS) == 5 and BOARD5.count("🎅") == 1 and BOARD5.index("🎅") == 15
MEM_SECS = 2.0


def s_memo5(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF0F1E2E, 0xFF04080D)
    snow(c, t, 40, 9, .3)
    kw = dict(cols=6, y0=760, h=850, col=0xFF1B2B3B)
    if sid == "h":
        memory_board2(c, t, BOARD5, **kw)
        rect(c, 70, 750, W - 140, 870, 0xF406101A, 30)
        draw_text(c, "NIVEL 5", W / 2, 930, 130, GOLD, outline=12)
        ring(c, W / 2, 1170, 150, 1.0, RED)
        draw_text(c, "2", W / 2, 1215, 150, WHITE, shadow=False)
        draw_text(c, "30 OBJETOS", W / 2, 1440, 90, WHITE, outline=10)
        draw_text(c, "¿LLEGAS AL FINAL?", W / 2, 1550, 60, RED, outline=8)
        return
    if sid == "s1":
        memory_board2(c, t, BOARD5, **kw)
        tv = d - (MEM_SECS + .2)
        left = clamp(1 - (lt - tv) / MEM_SECS) if lt > tv else 1.0
        ring(c, W / 2, 1720, 80, left, GOLD if left > .3 else RED)
        draw_text(c, str(max(0, math.ceil(left * MEM_SECS))), W / 2, 1752, 90, WHITE, shadow=False)
        return
    if sid == "s2":
        memory_board2(c, t, BOARD5, cover=1.0, **kw)
        draw_text(c, "¿CUÁNTOS", W / 2, 960, 90, WHITE, outline=10)
        K.emoji(c, "🎁", W / 2, 1140 + 8 * math.sin(t * 4), 160)
        draw_text(c, "HABÍA?", W / 2, 1340, 90, WHITE, outline=10)
        for i, o in enumerate(("4", "5", "6")):
            x = W / 2 + (i - 1) * 250
            rect(c, x - 95, 1400, 190, 130, 0xFF1B2030, 28)
            draw_text(c, o, x, 1495, 96, GOLD, shadow=False)
        return
    if sid == "s3":
        up = 1 - ease_out(clamp(lt / .6))
        memory_board2(c, t, BOARD5, hl=GIFTS, hl_k=clamp((lt - .6) / max(.5, d - 1.6)), cover=up, **kw)
        return
    if sid == "s4":
        cell = memory_board2(c, t, BOARD5, cover=1.0, **kw)
        draw_text(c, "LA IMPOSIBLE:", W / 2, 980, 80, GOLD, outline=8)
        draw_text(c, "¿QUIÉN ESTABA AQUÍ?", W / 2, 1090, 66, WHITE, outline=8)
        x, y = cell(15)
        p = .5 + .5 * math.sin(t * 6)
        rect(c, x - 70, y - 70, 140, 140, with_alpha(GOLD, .25 + .25 * p), 22)
        draw_text(c, "?", x, y + 36, 110, WHITE, outline=10)
        return
    memory_board2(c, t, BOARD5, cover=1.0, **kw)
    draw_text(c, "MAÑANA", W / 2, 900, 80, WHITE, outline=10)
    draw_text(c, "NIVEL 6", W / 2, 1005, 96, GOLD, outline=10)


V5103 = dict(slug="5103_test_memoria_nivel5", accent=GOLD, drone=0.02, scene=s_memo5, mood="misterio", music=0.03, voices=K.VOICES,
             send="A QUIEN PRESUME DE MEMORIA", dare=("s2", "RETA A QUIEN PRESUME DE MEMORIA", 1840),
             rehook=("s4", "AHORA LA IMPOSIBLE"), reveal=("s3", "LA RESPUESTA"),
             sfx=[("s1", f"e{0.2 + k}", "tick", .2) for k in range(2)] + [("s1", "e2.1", "bell", .18), ("s3", .7, "click", .2)], segs=[
    dict(id="h", who="nar", say="Nivel cinco: treinta objetos, y solo tienes dos segundos para memorizarlos.",
         cap="*NIVEL 5*: *30 OBJETOS*", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="Mira bien todos los objetos. ¡Ya!",
         cap="*¡YA!*", hold=MEM_SECS + .2),
    dict(id="s2", who="nar", cut=True, say="Se acabó, y sin hacer trampa: ¿cuántos regalos había?",
         cap="¿Cuántos *REGALOS*?", hold=1.2),
    dict(id="s3", who="nar", cut=True, say="Había cinco regalos. Si acertaste, estás en el nivel de los mejores.",
         cap="Había *5*", hold=0.4),
    dict(id="s4", who="nar", cut=True, say="Y la imposible: ¿quién estaba en la tercera fila, en la cuarta casilla?",
         cap="¿*QUIÉN* estaba aquí?", hold=1.0),
    dict(id="cta", who="nar", cut=True, say="Comenta tu respuesta sin volver a mirar, y sígueme: mañana sale el nivel seis.",
         cap="Comenta *SIN MIRAR* | mañana *NIVEL 6*"),
])


def ov_memo5(c, t, P):
    pass


# ============================ 5104 EL TRUCO EXPLICADO
def row(c, t, cards, y, w=150, a=1.0, cross=0.0):
    n = len(cards)
    for i, cd in enumerate(cards):
        x = W / 2 + (i - (n - 1) / 2) * (w + 16)
        card(c, cd, x, y + 5 * math.sin(t * 2 + i), w, a=a)
        if cross > 0:
            k = clamp(cross * n - i)
            if k > 0:
                c.drawLine(x - w * .4, y - w * .5, x - w * .4 + w * .8 * k, y - w * .5 + w * k, stroke(RED, 12))


def s_trick(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF0B3A24, 0xFF031409)
    for i in range(18):
        r = random.Random(i)
        c.drawCircle((r.uniform(0, W) + t * 30) % W, r.uniform(700, 1800), r.uniform(60, 160), fill(0x08FFFFFF))
    if sid == "h":
        row(c, t, SET_B, 1150, 170)
        rect(c, 80, 1420, W - 160, 230, 0xE0000000, 36)
        draw_text(c, "¿TE QUITÉ LA CARTA?", W / 2, 1515, 68, WHITE, shadow=False)
        draw_text(c, "TE ENGAÑÉ", W / 2, 1615, 90, GOLD, shadow=False)
        return
    if sid == "s1":
        draw_text(c, "ANTES", W / 2, 820, 60, WHITE, outline=8)
        row(c, t, SET_A, 1000, 150)
        k = ease_out(clamp((lt - .8) / .5))
        if k > 0:
            draw_text(c, "DESPUÉS", W / 2, 1230, 60, with_alpha(WHITE, k), outline=8)
            row(c, t, SET_B, 1410, 150, a=k)
        return
    if sid == "s2":
        draw_text(c, "ANTES", W / 2, 820, 60, WHITE, outline=8)
        row(c, t, SET_A, 1000, 150, cross=clamp((lt - .3) / max(.6, d - .8)))
        draw_text(c, "DESPUÉS", W / 2, 1230, 60, WHITE, outline=8)
        row(c, t, SET_B, 1410, 150)
        return
    if sid == "s3":
        row(c, t, SET_A, 1000, 150, a=.35)
        k = .5 + .5 * math.sin(t * 5)
        K.glow(c, W / 2, 1000, 420, GOLD, .25 + .2 * k)
        draw_text(c, "SOLO MIRASTE LA TUYA", W / 2, 1300, 70, GOLD, outline=10)
        draw_text(c, "REYES, REINAS Y JOTAS", W / 2, 1410, 56, WHITE, outline=8)
        draw_text(c, "TODAS SE PARECEN", W / 2, 1500, 56, WHITE, outline=8)
        return
    row(c, t, SET_B, 900, 170)


V5104 = dict(slug="5104_truco_cartas_explicado", accent=GOLD, drone=0.02, scene=s_trick, mood="luz", music=0.03, voices=K.VOICES,
             send="HAZLE EL TRUCO A ALGUIEN", dare=("s3", "PRUÉBALO CON UN AMIGO", 1840),
             rehook=("s2", "MIRA BIEN LAS DOS FILAS"),
             sfx=[("s1", .9, "bubble", .16), ("s2", .4, "click", .16)], segs=[
    dict(id="h", who="nar", say="¿Ayer te quité tu carta? Te engañé, y te lo explico en veinte segundos.",
         cap="¿Te quité tu carta? | *TE ENGAÑÉ*", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="Estas eran las seis del principio, y estas las cinco que quedaron.",
         cap="Las *6* y las *5*", hold=0.4),
    dict(id="s2", who="nar", cut=True, say="Míralas bien: no quité solo la tuya. Cambié las seis, ninguna se repite.",
         cap="Cambié *LAS SEIS*", hold=0.4),
    dict(id="s3", who="nar", cut=True, say="Como solo te fijaste en la tuya, y todas son reyes, reinas y jotas, tu cerebro no ve el cambio.",
         cap="Solo miraste *LA TUYA*", hold=0.4),
    dict(id="cta", who="nar", cut=True, say="Házselo a alguien que se crea muy listo, y comenta si cayó.",
         cap="Házselo a alguien | y comenta *SI CAYÓ*"),
])


def ov_trick(c, t, P):
    pass


VIDEOS = {"5101": V5101, "5102": V5102, "5103": V5103, "5104": V5104}
OVS = {"5101": ov_tonight, "5102": ov_uvas, "5103": ov_memo5, "5104": ov_trick}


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
