"""Producción 14/12/2026 — RETO 10.000, día 15 (lunes). Todo 2D salvo la ciudad. Voz: core.VOICES (= supertonicR:5) en todo
(Hugging Face sigue con 403 del proxy: Chatterbox/F5/XTTS imposibles).
MEJORA DEL DÍA (motor v55): `radar()` = pantalla de radar PPI por código (barrido con estela de fósforo, anillos, blips que se
  encienden al pasar el haz y se apagan) y `sun_arc()` = horizonte con el arco del Sol, Sol que se pone y reloj digital de la hora
  real; además `news_ad()` (recorte de periódico con anuncio) para storytimes con documento.
  5201 EXPLOTAR · NOTICIA ÚTIL CON PLAN: Gemínidas, ÚLTIMA NOCHE BUENA (IGN: máximo 14/12 ~15 h; 'tanto la noche anterior como la
       siguiente tendrán alta actividad'; hasta 150/h; sin prismáticos; tumbarse). Explota el récord del reto: Gemínidas 13/12 =
       22 envíos en 1.177 de alcance (18,7/1k), 7 guardados.
  5202 EXPLORAR · STORYTIME REAL CON GIRO: el número equivocado que creó el rastreador de Papá Noel (Smithsonian Air & Space:
       30/11/1955, anuncio de Sears 'Call me direct on my telephone', un niño marcó mal y llamó al coronel Harry Shoup, director
       de operaciones de CONAD; su equipo añadió el trineo al mapa de seguimiento; 1958 NORAD lo continuó; hoy noradsanta.org el
       24/12. NPR 19/12/2014: 'his red phone number'). Plan para el 24 con niños = patrón de la noticia útil.
  5203 EXPLOTAR · TEST DE MEMORIA NIVEL 6 = NIVEL FINAL (prometido el 13/12; único formato >1.000 de alcance todos los días):
       36 objetos, 2 segundos. Cierra la serie.
  5204 EXPLORAR · DATO DE CALENDARIO CON 'TÚ': 'ya anochece más tarde' (sunrise-sunset.org, Madrid 12/2026: puesta más temprana
       17:48:07 el 7 y el 8/12; 14/12 17:48:52; 21/12 17:51:26, día más corto 9 h 17 min; 31/12 ~17:58; amanecer 8:24 el 7/12 →
       8:30 el 14/12 → 8:34 el 21/12 → 8:38 el 31/12). Giro: el amanecer sigue retrasándose hasta enero."""
import math, sys, random
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, vgrad, stars, snow
from dia_20261210 import ring, memory_board2
from dia_20261212 import meteor_sky
from dia_20261213 import checklist
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB18CFF
RGREEN = 0xFF39FF7A


# ============================ motor v55
def radar(c, t, cx=W / 2, cy=1180, r=360, speed=1.4, blips=(), a=1.0, label=None):
    """v55: radar PPI. `blips` = [(ángulo_rad, radio 0–1, color, emoji|None)]: se encienden al pasar el haz y se desvanecen."""
    c.drawCircle(cx, cy, r + 18, fill(with_alpha(0xFF0B1A10, a)))
    c.drawCircle(cx, cy, r, fill(with_alpha(0xFF04120A, a)))
    for k in (1, 2, 3, 4):
        c.drawCircle(cx, cy, r * k / 4, stroke(with_alpha(0x6639FF7A, a), 3))
    c.drawLine(cx - r, cy, cx + r, cy, stroke(with_alpha(0x4439FF7A, a), 2))
    c.drawLine(cx, cy - r, cx, cy + r, stroke(with_alpha(0x4439FF7A, a), 2))
    ang = (t * speed) % (2 * math.pi)
    # estela de fósforo: abanico de 40 cuñas
    for i in range(40):
        a0 = ang - i * .025
        p = skia.Path(); p.moveTo(cx, cy)
        p.lineTo(cx + math.cos(a0) * r, cy + math.sin(a0) * r)
        p.lineTo(cx + math.cos(a0 - .03) * r, cy + math.sin(a0 - .03) * r); p.close()
        c.drawPath(p, fill(with_alpha(RGREEN, a * .35 * (1 - i / 40) ** 2)))
    c.drawLine(cx, cy, cx + math.cos(ang) * r, cy + math.sin(ang) * r, stroke(with_alpha(RGREEN, a), 5))
    for (ba, br, col, em) in blips:
        since = (ang - ba) % (2 * math.pi)
        glow = max(0.0, 1 - since / 4.5)
        x, y = cx + math.cos(ba) * r * br, cy + math.sin(ba) * r * br
        if em:
            K.emoji(c, em, x, y, 90, alpha=a * (.35 + .65 * glow))
        K.glow(c, x, y, 60, col, a * glow * .8)
        c.drawCircle(x, y, 12, fill(with_alpha(col, a * (.3 + .7 * glow))))
    if label:
        draw_text(c, label, cx, cy + r + 90, 52, with_alpha(RGREEN, a), shadow=False)


def sun_arc(c, t, k, cx=W / 2, hy=1320, R=440, clock=None, sky=True):
    """v55: horizonte con el arco del Sol. k 0–1 = posición en el arco (1 = puesta). `clock` = texto del reloj digital."""
    if sky:
        dusk = clamp((k - .6) / .4)
        top = K.lerp_color(0xFF4FA3E0, 0xFF1A1440, dusk) if hasattr(K, "lerp_color") else (0xFF4FA3E0 if dusk < .5 else 0xFF1A1440)
        vgrad(c, top, 0xFFFF9A5A if dusk > .2 else 0xFFBFE3FF)
    # arco punteado
    for i in range(41):
        a0 = math.pi * i / 40
        c.drawCircle(cx - math.cos(a0) * R, hy - math.sin(a0) * R * .62, 5, fill(0x88FFFFFF))
    a0 = math.pi * clamp(k)
    sx, sy = cx - math.cos(a0) * R, hy - math.sin(a0) * R * .62
    K.glow(c, sx, sy, 150, 0xFFFFD27A, .8)
    c.drawCircle(sx, sy, 62, fill(0xFFFFD25A))
    rect(c, 0, hy, W, H - hy, 0xFF14202E, 0)
    for i in range(9):  # tejados
        x = i * 130 - 20; hh = 60 + (i * 37 % 90)
        rect(c, x, hy - hh, 110, hh + 4, 0xFF14202E, 6)
        if k > .8:
            rect(c, x + 30, hy - hh + 20, 22, 22, with_alpha(0xFFFFD27A, clamp((k - .8) * 5)), 3)
    if clock:
        rect(c, W / 2 - 230, hy + 90, 460, 150, 0xF0000000, 30)
        draw_text(c, clock, W / 2, hy + 200, 104, GOLD, shadow=False)


def news_ad(c, t, cx, cy, s=1.0, a=1.0, hl=0.0):
    """v55: recorte de periódico amarillento con un anuncio enmarcado ('LLÁMAME' + teléfono); hl 0–1 = rodea el número en rojo."""
    w, h = 620 * s, 760 * s
    c.save(); c.translate(cx, cy); c.rotate(-3)
    rect(c, -w / 2, -h / 2, w, h, with_alpha(0xFFEDE3C8, a), 6)
    for i in range(14):
        rect(c, -w / 2 + 30 * s, -h / 2 + 40 * s + i * 22 * s, (w - 60 * s) * (.5 if i % 5 == 4 else .95), 8 * s, with_alpha(0x55302010, a), 2)
    rect(c, -w / 2 + 50 * s, -h / 2 + 360 * s, w - 100 * s, 360 * s, with_alpha(0xFFFFFFFF, a), 8)
    c.drawRect(skia.Rect(-w / 2 + 50 * s, -h / 2 + 360 * s, w / 2 - 50 * s, -h / 2 + 720 * s), stroke(with_alpha(0xFF302010, a), 5))
    K.emoji(c, "🎅", 0, -h / 2 + 450 * s, 110 * s, alpha=a)
    draw_text(c, "¡LLÁMAME!", 0, -h / 2 + 570 * s, 54 * s, with_alpha(0xFFB3121F, a), shadow=False)
    draw_text(c, "ESTE NÚMERO", 0, -h / 2 + 660 * s, 56 * s, with_alpha(0xFF201008, a), shadow=False)
    if hl > 0:
        p = skia.Path(); n = int(48 * clamp(hl))
        for i in range(n + 1):
            q = i / 48 * 2 * math.pi
            x, y = math.cos(q) * 190 * s, -h / 2 + 645 * s + math.sin(q) * 60 * s
            (p.moveTo if i == 0 else p.lineTo)(x, y)
        c.drawPath(p, stroke(with_alpha(RED, a), 8))
    c.restore()


# ============================ 5201 Gemínidas, ÚLTIMA NOCHE
STEPS = [("🌑", "LEJOS DE LAS FAROLAS"), ("🧥", "ABRÍGATE BIEN"), ("🛏", "TÚMBATE Y MIRA ARRIBA"), ("⏳", "DALE 20 MINUTOS")]


def s_last(c, t, P, V):
    sid, lt, d = seg(P, t)
    rate = {"h": 2.4, "s1": 2.2, "s2": 1.8, "s3": 1.6, "cta": 3.0}.get(sid, 2)
    meteor_sky(c, t, rate)
    if sid == "h":
        p = 1 + .04 * math.sin(t * 7)
        draw_text(c, "¿TE LAS", W / 2, 840, 100, WHITE, outline=10)
        draw_text(c, "PERDISTE?", W / 2, 960, 120 * p, GOLD, outline=12)
        rect(c, W / 2 - 330, 1030, 660, 110, 0xD0B3121F, 34)
        draw_text(c, "HOY, LA ÚLTIMA", W / 2, 1108, 66, WHITE, shadow=False)
        K.emoji(c, "🌠", W / 2, 1320 + 10 * math.sin(t * 3), 200)
        return
    if sid == "s1":
        # calendario: 13 tachado (anoche), 14 marcado
        for i, (dn, lab) in enumerate((("13", "ANOCHE"), ("14", "ESTA NOCHE"))):
            x = W / 2 + (i - .5) * 380
            rect(c, x - 150, 820, 300, 320, 0xF0F4F0E6, 26)
            rect(c, x - 150, 820, 300, 80, RED, 26)
            draw_text(c, "DIC", x, 880, 46, WHITE, shadow=False)
            draw_text(c, dn, x, 1060, 150, INK, shadow=False)
            draw_text(c, lab, x, 1210, 46, GOLD if i else WHITE, outline=8)
            if i == 1:
                k = .5 + .5 * math.sin(t * 6)
                c.drawRoundRect(skia.Rect(x - 160, 810, x + 160, 1150), 30, 30, stroke(with_alpha(GREEN, .6 + .4 * k), 10))
        return
    if sid == "s2":
        draw_text(c, "TODAVÍA HAY", W / 2, 880, 80, WHITE, outline=10)
        draw_text(c, "MUCHAS", W / 2, 1000, 120, CYAN, outline=12)
        k = ease_out(clamp((lt - .5) / .5))
        rect(c, W / 2 - 330, 1080, 660, 110, with_alpha(0xB0000000, k), 34)
        draw_text(c, "DESPUÉS, HASTA 2027", W / 2, 1157, 58, with_alpha(GOLD, k), shadow=False)
        return
    if sid == "s3":
        checklist(c, t, STEPS, lt, y0=840, step=180, gap=.55, done=int(clamp((lt - .4) / max(.5, d - .8)) * 4.99))
        return
    K.emoji(c, "🌠", W / 2, 950 + 10 * math.sin(t * 3), 200)


V5201 = dict(slug="5201_geminidas_ultima_noche", accent=GOLD, drone=0.02, scene=s_last, mood="misterio", music=0.035, voices=K.VOICES,
             send="A QUIEN SE LAS PERDIÓ", dare=("s2", "¿A QUIÉN TE LLEVAS HOY?", 1840),
             rehook=("s3", "ASÍ LAS VES SEGURO"),
             sfx=[("s3", .4 + .55 * i, "click", .18) for i in range(4)], segs=[
    dict(id="h", who="nar", say="¿Te perdiste las estrellas fugaces anoche? Tranquilo, esta noche tienes la última oportunidad buena.",
         cap="¿Te las *PERDISTE*? | *HOY, LA ÚLTIMA*", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="El máximo de las Gemínidas fue hoy a media tarde, así que esta noche siguen cayendo muchas.",
         cap="Esta noche *SIGUEN*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Pueden verse decenas por hora, y las Gemínidas no vuelven hasta el año que viene.",
         cap="Después, *HASTA 2027*", hold=0.2),
    dict(id="s3", who="nar", cut=True, say="Lejos de las farolas, bien abrigado, tumbado mirando arriba, y dale unos minutos a tus ojos.",
         cap="Lejos de *FAROLAS* | y *TUMBADO*", hold=0.6),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien se las perdió anoche, y comenta cuántas viste tú.",
         cap="Mándaselo a quien | *SE LAS PERDIÓ*"),
])


def ov_last(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s1" and lt > 1.6:
        K.tag(c, W / 2, 1840, "IGN · MÁXIMO 14/12 HACIA LAS 15 H", lt - 1.6, accent=WHITE, size=28)


# ============================ 5202 STORYTIME: el número equivocado (NORAD)
def s_norad(c, t, P, V):
    sid, lt, d = seg(P, t)
    if sid in ("h", "s3", "s4", "cta"):
        vgrad(c, 0xFF03100A, 0xFF000000)
    else:
        vgrad(c, 0xFF2A1C10, 0xFF0E0904)
    if sid == "h":
        radar(c, t, cy=1150, r=330, speed=2.0, blips=[(-.9, .7, RED, "🦌")])
        rect(c, 80, 1530, W - 160, 200, 0xE6000000, 36)
        draw_text(c, "UN NIÑO SE EQUIVOCÓ", W / 2, 1610, 62, WHITE, shadow=False)
        draw_text(c, "DE NÚMERO…", W / 2, 1700, 76, GOLD, shadow=False)
        return
    if sid == "s1":
        k = ease_out(clamp(lt / .6))
        news_ad(c, t, W / 2, lerp(1500, 1180, k), s=1.0, hl=clamp((lt - 1.4) / 1.0))
        draw_text(c, "1955", W / 2, 760, 110, GOLD, outline=12)
        return
    if sid == "s2":
        # teléfono rojo que suena en una base militar
        sh = 8 * math.sin(t * 60) if (lt % 1.2) < .7 else 0
        rect(c, 120, 1350, W - 240, 60, 0xFF3A2A1A, 10)
        K.glow(c, W / 2, 1150, 260, RED, .35 + .25 * math.sin(t * 12))
        K.emoji(c, "📞", W / 2 + sh, 1150, 300)
        draw_text(c, "TELÉFONO SECRETO", W / 2, 1520, 66, RED, outline=10)
        draw_text(c, "DEFENSA AÉREA DE EE. UU.", W / 2, 1610, 50, WHITE, outline=8)
        return
    if sid == "s3":
        radar(c, t, cy=1150, r=360, speed=1.8, blips=[(-.9, .72, RED, "🛷"), (2.2, .45, RGREEN, None), (.6, .3, RGREEN, None)])
        draw_text(c, "PAPÁ NOEL, EN EL MAPA", W / 2, 1640, 58, GOLD, outline=10)
        return
    if sid == "s4":
        k = ease_out(clamp(lt / .6))
        radar(c, t, cy=1080, r=300, speed=1.8, a=.5, blips=[(-.9, .72, RED, "🛷")])
        rect(c, 90, 1420, W - 180, 260, with_alpha(0xF0101826, k), 36)
        draw_text(c, "71 AÑOS DESPUÉS", W / 2, 1510, 64, with_alpha(WHITE, k), shadow=False)
        draw_text(c, "TODAVÍA LO HACEN", W / 2, 1610, 70, with_alpha(GREEN, k), shadow=False)
        return
    radar(c, t, cy=1000, r=280, speed=1.8, blips=[(-.9, .72, RED, "🛷")])
    rect(c, 110, 1350, W - 220, 130, 0xF0000000, 34)
    draw_text(c, "noradsanta.org · 24/12", W / 2, 1435, 56, GOLD, shadow=False)


V5202 = dict(slug="5202_numero_equivocado_norad", accent=RED, drone=0.02, scene=s_norad, mood="misterio", music=0.035, voices=K.VOICES,
             send="A QUIEN TIENE NIÑOS EN CASA", dare=("s3", "MÁNDASELO A QUIEN TIENE NIÑOS", 1840),
             rehook=("s3", "Y NO COLGÓ"), reveal=("s4", "EL FINAL"),
             sfx=[("s2", .2 + 1.2 * k, "bell", .14) for k in range(3)] + [("s3", .3, "tick", .15)], segs=[
    dict(id="h", who="nar", say="Un niño marcó mal un número de teléfono, y cambió la Navidad para siempre.",
         cap="Un niño se equivocó *DE NÚMERO*", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="En mil novecientos cincuenta y cinco, unos grandes almacenes publicaron un anuncio: llama a Papá Noel.",
         cap="*LLAMA A PAPÁ NOEL*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Pero un niño marcó mal, y sonó el teléfono secreto de la defensa aérea de Estados Unidos.",
         cap="Sonó un teléfono *SECRETO*", hold=0.3),
    dict(id="s3", who="nar", cut=True, say="El coronel Harry Shoup no colgó: siguió el juego, y su equipo puso a Papá Noel en el radar.",
         cap="Puso a Papá Noel | *EN EL RADAR*", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Y lo siguen haciendo: cada veinticuatro de diciembre, puedes ver su trineo en directo.",
         cap="Cada *24* de diciembre", hold=0.4),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien tenga niños en casa, para que lo sigan juntos en Nochebuena.",
         cap="Mándaselo a quien | tenga *NIÑOS*"),
])


def ov_norad(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s1" and lt > 1.0:
        K.tag(c, W / 2, 1840, "SMITHSONIAN AIR & SPACE · 30/11/1955", lt - 1.0, accent=WHITE, size=28)
    if sid == "s4" and lt > .8:
        K.tag(c, W / 2, 1840, "NORAD: DESDE 1958 · NORADSANTA.ORG", lt - .8, accent=WHITE, size=28)


# ============================ 5203 TEST DE MEMORIA NIVEL 6 = FINAL (6×6, 2 s)
BOARD6 = ["⭐", "🎁", "🦌", "🍪", "🔔", "🎄",
          "🧦", "⭐", "🍬", "⛄", "🎁", "🔔",
          "🎄", "🍪", "🦌", "⭐", "🧦", "🍬",
          "🔔", "⛄", "🎄", "🎁", "🦉", "🍪",
          "🍬", "🎁", "🧦", "🔔", "⭐", "🦌",
          "🍪", "🎄", "⭐", "🍬", "⛄", "⭐"]
STARS6 = [i for i, e in enumerate(BOARD6) if e == "⭐"]
assert len(BOARD6) == 36 and len(STARS6) == 6 and BOARD6.count("🦉") == 1 and BOARD6.index("🦉") == 22
MEM_SECS = 2.0


def s_memo6(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF1E0F2E, 0xFF07040D)
    snow(c, t, 40, 9, .3)
    kw = dict(cols=6, y0=740, h=900, col=0xFF2B1B3B)
    if sid == "h":
        memory_board2(c, t, BOARD6, **kw)
        rect(c, 70, 730, W - 140, 920, 0xF40A0612, 30)
        draw_text(c, "NIVEL FINAL", W / 2, 920, 120, RED, outline=12)
        ring(c, W / 2, 1160, 150, 1.0, GOLD)
        draw_text(c, "2", W / 2, 1205, 150, WHITE, shadow=False)
        draw_text(c, "36 OBJETOS", W / 2, 1430, 90, WHITE, outline=10)
        draw_text(c, "CASI NADIE LO PASA", W / 2, 1540, 58, GOLD, outline=8)
        return
    if sid == "s1":
        memory_board2(c, t, BOARD6, **kw)
        tv = d - (MEM_SECS + .2)
        left = clamp(1 - (lt - tv) / MEM_SECS) if lt > tv else 1.0
        ring(c, W / 2, 1735, 80, left, GOLD if left > .3 else RED)
        draw_text(c, str(max(0, math.ceil(left * MEM_SECS))), W / 2, 1767, 90, WHITE, shadow=False)
        return
    if sid == "s2":
        memory_board2(c, t, BOARD6, cover=1.0, **kw)
        draw_text(c, "¿CUÁNTAS", W / 2, 950, 90, WHITE, outline=10)
        K.emoji(c, "⭐", W / 2, 1130 + 8 * math.sin(t * 4), 160)
        draw_text(c, "HABÍA?", W / 2, 1330, 90, WHITE, outline=10)
        for i, o in enumerate(("5", "6", "7")):
            x = W / 2 + (i - 1) * 250
            rect(c, x - 95, 1390, 190, 130, 0xFF201B30, 28)
            draw_text(c, o, x, 1485, 96, GOLD, shadow=False)
        return
    if sid == "s3":
        up = 1 - ease_out(clamp(lt / .6))
        memory_board2(c, t, BOARD6, hl=STARS6, hl_k=clamp((lt - .6) / max(.5, d - 1.6)), cover=up, **kw)
        return
    if sid == "s4":
        cell = memory_board2(c, t, BOARD6, cover=1.0, **kw)
        draw_text(c, "LA ÚLTIMA:", W / 2, 960, 80, GOLD, outline=8)
        draw_text(c, "¿QUÉ ANIMAL SE COLÓ?", W / 2, 1070, 64, WHITE, outline=8)
        x, y = cell(22)
        p = .5 + .5 * math.sin(t * 6)
        rect(c, x - 64, y - 64, 128, 128, with_alpha(GOLD, .25 + .25 * p), 22)
        draw_text(c, "?", x, y + 34, 100, WHITE, outline=10)
        return
    memory_board2(c, t, BOARD6, cover=1.0, **kw)
    draw_text(c, "¿LO PASASTE?", W / 2, 950, 90, GOLD, outline=10)


V5203 = dict(slug="5203_test_memoria_final", accent=RED, drone=0.02, scene=s_memo6, mood="misterio", music=0.03, voices=K.VOICES,
             send="A QUIEN PRESUME DE MEMORIA", dare=("s2", "RETA A QUIEN PRESUME DE MEMORIA", 1840),
             rehook=("s4", "LA QUE NADIE VE"), reveal=("s3", "LA RESPUESTA"),
             sfx=[("s1", f"e{0.2 + k}", "tick", .2) for k in range(2)] + [("s1", "e2.1", "bell", .18), ("s3", .7, "click", .2)], segs=[
    dict(id="h", who="nar", say="Nivel final: treinta y seis objetos, y solo tienes dos segundos. Casi nadie lo pasa.",
         cap="*NIVEL FINAL*: *36 OBJETOS*", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="Mira bien todos los objetos. ¡Ya!",
         cap="*¡YA!*", hold=MEM_SECS + .2),
    dict(id="s2", who="nar", cut=True, say="Se acabó, y sin hacer trampa: ¿cuántas estrellas había?",
         cap="¿Cuántas *ESTRELLAS*?", hold=1.2),
    dict(id="s3", who="nar", cut=True, say="Había seis estrellas. Si acertaste, tu memoria es de otro nivel.",
         cap="Había *6*", hold=0.4),
    dict(id="s4", who="nar", cut=True, say="Y la última: entre tanta Navidad, se coló un animal que no pinta nada. ¿Cuál era?",
         cap="¿Qué *ANIMAL* se coló?", hold=1.0),
    dict(id="cta", who="nar", cut=True, say="Comenta el animal sin volver a mirar, y mándaselo a quien presume de memoria.",
         cap="Comenta *SIN MIRAR* | y *RETA* a alguien"),
])


def ov_memo6(c, t, P):
    pass


# ============================ 5204 YA ANOCHECE MÁS TARDE
def s_dusk(c, t, P, V):
    sid, lt, d = seg(P, t)
    if sid == "h":
        sun_arc(c, t, .93 + .02 * math.sin(t * 2), clock="17:48")
        rect(c, 80, 760, W - 160, 230, 0xE0000000, 36)
        draw_text(c, "BUENA NOTICIA", W / 2, 855, 64, WHITE, shadow=False)
        draw_text(c, "PARA TUS TARDES", W / 2, 955, 80, GOLD, shadow=False)
        return
    if sid == "s1":
        k = clamp(lt / max(1, d - .3))
        sun_arc(c, t, .7 + .3 * k, clock="17:48 · 7 DIC")
        return
    if sid == "s2":
        # tabla de puestas: 7 dic → 14 → 21 → 31
        vgrad(c, 0xFF1A1440, 0xFF0A0818)
        rows = (("7 DIC", "17:48"), ("14 DIC", "17:49"), ("21 DIC", "17:51"), ("31 DIC", "17:58"))
        for i, (dd, hh) in enumerate(rows):
            k = ease_out(clamp((lt - i * .45) / .4))
            if k <= 0:
                continue
            y = 880 + i * 190
            rect(c, 110, y - 75, W - 220, 150, with_alpha(0xD0101826, k), 30)
            draw_text(c, dd, 300, y + 22, 58, with_alpha(WHITE, k), shadow=False)
            draw_text(c, hh, W - 300, y + 24, 70, with_alpha(GOLD if i else 0xFFFF9A5A, k), shadow=False)
            if i:
                draw_text(c, "▲", W - 150, y + 20, 44, with_alpha(GREEN, k), shadow=False)
        return
    if sid == "s3":
        vgrad(c, 0xFF0A0818, 0xFF1A2440)
        stars(c, t, 60, 3, 900)
        k = clamp(lt / max(1, d - .3))
        draw_text(c, "PERO…", W / 2, 860, 100, RED, outline=10)
        draw_text(c, "AMANECE MÁS TARDE", W / 2, 980, 72, WHITE, outline=10)
        K.emoji(c, "⏰", W / 2 + 6 * math.sin(t * 40) * (lt % 1 < .4), 1220, 200)
        hh = 24 + int(lerp(0, 14, k))
        rect(c, W / 2 - 230, 1400, 460, 150, 0xF0000000, 30)
        draw_text(c, f"8:{hh:02d}", W / 2, 1510, 104, GOLD, shadow=False)
        return
    if sid == "s4":
        vgrad(c, 0xFF1A1440, 0xFF0A0818)
        draw_text(c, "EL DÍA MÁS CORTO", W / 2, 900, 72, WHITE, outline=10)
        draw_text(c, "21 DIC", W / 2, 1040, 120, CYAN, outline=12)
        draw_text(c, "9 H 17 MIN DE LUZ", W / 2, 1180, 64, GOLD, outline=8)
        return
    sun_arc(c, t, .96, clock="17:58")


V5204 = dict(slug="5204_ya_anochece_mas_tarde", accent=GOLD, drone=0.02, scene=s_dusk, mood="luz", music=0.035, voices=K.VOICES,
             send="A QUIEN ODIA QUE ANOCHEZCA PRONTO", dare=("s2", "MÁNDASELO A QUIEN SE QUEJA", 1840),
             rehook=("s3", "PERO HAY TRAMPA"),
             sfx=[("s2", .1 + .45 * i, "click", .15) for i in range(4)], segs=[
    dict(id="h", who="nar", say="¿Odias que anochezca tan pronto? Pues tengo una buena noticia: ya anochece más tarde.",
         cap="Ya anochece *MÁS TARDE*", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="En Madrid, el sol se puso más pronto que nunca el siete y el ocho de diciembre.",
         cap="Lo peor fue el *7 Y EL 8*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Desde entonces, cada tarde gana unos segundos, y en Nochevieja serán casi diez minutos más.",
         cap="Nochevieja: *CASI +10 MIN*", hold=0.3),
    dict(id="s3", who="nar", cut=True, say="Pero hay trampa: por las mañanas pasa lo contrario, y sigue amaneciendo más tarde hasta enero.",
         cap="Amanece *MÁS TARDE* | hasta *ENERO*", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Y aun así, el día más corto del año es el veintiuno de diciembre.",
         cap="El más corto: *21 DIC*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien se queja todos los días de que anochece pronto.",
         cap="Mándaselo a quien | *SE QUEJA* de la noche"),
])


def ov_dusk(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s1" and lt > .8:
        K.tag(c, W / 2, 1840, "SUNRISE-SUNSET.ORG · MADRID 2026", lt - .8, accent=WHITE, size=28)


VIDEOS = {"5201": V5201, "5202": V5202, "5203": V5203, "5204": V5204}
OVS = {"5201": ov_last, "5202": ov_norad, "5203": ov_memo6, "5204": ov_dusk}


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
