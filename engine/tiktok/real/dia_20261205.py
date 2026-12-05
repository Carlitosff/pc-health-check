"""Producción 05/12/2026 — RETO 10.000, día 6. Todo 2D (el 3D hunde vistas, AVISO 27/11). Voz: core.VOICES (= supertonicR:5, ganadora del A/B).
MEJORA DEL DÍA: vídeos más cortos (objetivo 20–28 s; el tiempo medio está en 11–14 s) → `python3 dia_20261205.py dur` avisa si pasan de 28 s.
  4301 EXPLOTAR · RANKING TOP 5 (el formato con más vistas ayer, 1.211): '¿qué animal duerme MÁS?' (U. Washington, Neuroscience for Kids,
       'Average Total Sleep Time'): murciélago marrón 19,9 h · zarigüeya norteamericana 19,4 · armadillo gigante 18,1 · pitón 18 · mono nocturno 17;
       bebé humano 16 (fuera del top), gato 12,1, adulto 8.
  4302 EXPLORAR · NOTICIA DE ESTA SEMANA: dos gorilas hermanas (Amelia y Lisha, Safari de Ramat Gan, Israel) hacen de ESCALERA para arrancar
       una rama a ~4,5 m porque el tronco tiene una barrera eléctrica; 3 veces (2021, 2024, 2025); 'not particularly close in their everyday lives'.
       Universidad de Tel Aviv, revista Primates 2026; ScienceDaily 03/12/2026.
  4303 EXPLOTAR · MITO DE NAVIDAD con voto: '¿Coca-Cola vistió de rojo a Papá Noel?' → NO. Coca-Cola (web propia): 'did not create the legend
       of Santa Claus'; Sundblom 1931. White Rock, Life 13/12/1923 (Munsey, Bottles and Extras 2003); tarjeta de Louis Prang 1885 con traje rojo
       (mismo artículo); Snopes: ejemplos de 1906, 1908 y 1925.
  4304 EXPLORAR · '¿QUÉ HARÍAS TÚ?' con MONIGOTE (formato no publicado en 7 días): problema de Monty Hall. Simulado con assert: cambiar gana 2/3."""
import math, sys, random
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, vgrad, stars, snow, moon
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB18CFF


# ============================ 4301 ranking: ¿qué animal duerme MÁS?
def armadillo(c, x, y, s, a=1.0):
    col = with_alpha(0xFFB9A58C, a); dk = with_alpha(0xFF7E6A52, a)
    c.drawLine(x - 70 * s, y + 10 * s, x - 120 * s, y + 30 * s, stroke(col, 12 * s))  # cola
    c.drawOval(skia.Rect.MakeXYWH(x - 80 * s, y - 50 * s, 150 * s, 90 * s), fill(col))
    for k in range(5):
        xx = x - 50 * s + k * 25 * s
        c.drawLine(xx, y - 46 * s, xx, y + 36 * s, stroke(dk, 5 * s))
    path = skia.Path(); path.moveTo(x + 60 * s, y - 20 * s); path.lineTo(x + 120 * s, y + 10 * s); path.lineTo(x + 60 * s, y + 25 * s); path.close()
    c.drawPath(path, fill(col))
    c.drawOval(skia.Rect.MakeXYWH(x + 62 * s, y - 38 * s, 16 * s, 26 * s), fill(col))
    c.drawCircle(x + 88 * s, y - 2 * s, 4 * s, fill(with_alpha(INK, a)))
    for k in (-40, 40):
        c.drawLine(x + k * s, y + 30 * s, x + k * s, y + 48 * s, stroke(dk, 12 * s))


def opossum(c, x, y, s, a=1.0):
    col = with_alpha(0xFF9EA3AB, a); pink = with_alpha(0xFFF2A7B8, a)
    p = skia.Path(); p.moveTo(x - 70 * s, y + 10 * s); p.cubicTo(x - 130 * s, y + 20 * s, x - 140 * s, y - 40 * s, x - 110 * s, y - 50 * s)
    c.drawPath(p, stroke(pink, 9 * s))
    c.drawOval(skia.Rect.MakeXYWH(x - 80 * s, y - 45 * s, 140 * s, 85 * s), fill(col))
    head = skia.Path(); head.moveTo(x + 40 * s, y - 40 * s); head.lineTo(x + 125 * s, y); head.lineTo(x + 40 * s, y + 20 * s); head.close()
    c.drawPath(head, fill(with_alpha(0xFFF1F1EE, a)))
    c.drawCircle(x + 125 * s, y, 7 * s, fill(pink))
    c.drawCircle(x + 52 * s, y - 42 * s, 14 * s, fill(with_alpha(INK, a)))
    c.drawCircle(x + 80 * s, y - 12 * s, 4 * s, fill(with_alpha(INK, a)))
    for k in (-40, 30):
        c.drawLine(x + k * s, y + 30 * s, x + k * s, y + 50 * s, stroke(col, 12 * s))


RANK = [(5, "🐒", "MONO NOCTURNO", 17.0, "17 h"), (4, "🐍", "PITÓN", 18.0, "18 h"), (3, "ARM", "ARMADILLO GIGANTE", 18.1, "18,1 h"),
        (2, "ZAR", "ZARIGÜEYA", 19.4, "19,4 h"), (1, "🦇", "MURCIÉLAGO MARRÓN", 19.9, "19,9 h")]
assert [r[3] for r in RANK] == sorted(r[3] for r in RANK)
assert all(r[3] > 16 for r in RANK)  # el bebé humano (16 h) queda fuera del top 5


def animal(c, em, x, y, size, a=1.0):
    if em == "ARM":
        armadillo(c, x, y, size / 210, a)
    elif em == "ZAR":
        opossum(c, x, y, size / 210, a)
    else:
        K.emoji(c, em, x, y, size, alpha=a)


def reveal_at(sid, lt, d):
    if sid == "h":
        return 0, None
    if sid == "s1":
        return 1, lt - .8
    if sid == "s2":
        return (2, lt - .8) if lt < d * .45 else (3, lt - d * .45)
    if sid == "s3":
        return 4, lt - .8
    if sid == "s4":
        return 5, lt - .8
    return 5, 9


def s_more(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF0B1230, 0xFF04060F)
    stars(c, t, 70, 12, 1900, .6)
    n, la = reveal_at(sid, lt, d)
    if sid != "h":
        moon(c, W - 150, 760, 50)
    for i, (pos, em, name, hrs, lab) in enumerate(RANK if sid != "h" else []):
        y = 880 + (pos - 1) * 150
        shown = i < n
        rect(c, 70, y - 62, W - 140, 124, 0x22FFFFFF if not shown else 0x3DFFFFFF, 24)
        draw_text(c, f"{pos}", 130, y + 22, 64, GOLD if pos == 1 else WHITE)
        if shown:
            k = 1.0 if (i < n - 1 or la is None) else ease_out(clamp(la / .5))
            animal(c, em, 250, y, 96 * (.5 + .5 * k), k)
            draw_text(c, name, 330, y - 8, 42, WHITE, align="left", shadow=False)
            rect(c, 330, y + 20, W - 560, 20, 0x33FFFFFF, 10)
            rect(c, 330, y + 20, max(12, (W - 560) * hrs / 24 * k), 20, PURP if pos > 1 else GOLD, 10)
            draw_text(c, lab, W - 120, y + 18, 46, GOLD if pos == 1 else PURP, align="right", shadow=False)
        else:
            draw_text(c, "?", 250, y + 22, 72, 0x66FFFFFF, shadow=False)
    if sid != "h" and n >= 1:
        draw_text(c, "HORAS DORMIDO AL DÍA (DE 24)", W / 2, 1690, 32, 0x99FFFFFF, shadow=False)
    if la is not None and 0 <= la < 1.6 and n > 0:
        pos, em, name, hrs, lab = RANK[n - 1]
        a = 1 - ease_io((la - 1.0) / .6)
        s = K.ease_back(clamp(la / .35), 2.2)
        c.drawPaint(skia.Paint(Color=with_alpha(0xFF000000, .55 * a)))
        K.glow(c, W / 2, 1180, 300, GOLD if pos == 1 else PURP, .7 * a)
        animal(c, em, W / 2, 1150, 380 * s, a)
        draw_text(c, lab, W / 2, 1450, 120 * s, GOLD if pos == 1 else PURP, alpha=a, outline=12)
    if sid == "h":
        # frame 0: reloj de 24 h casi entero en morado (19,9 h dormido) con el ? encima
        cx, cy, r = W / 2, 1180, 300
        c.drawCircle(cx, cy, r, fill(0xFF141B3A))
        sweep = 360 * 19.9 / 24 * min(1, .35 + t / 2.2)
        pth = skia.Path(); pth.moveTo(cx, cy); pth.arcTo(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), -90, sweep, False); pth.close()
        c.drawPath(pth, fill(with_alpha(PURP, .85)))
        c.drawCircle(cx, cy, r, stroke(WHITE, 8))
        K.emoji(c, "😴", cx, cy - 20, 220 + 10 * math.sin(t * 3))
        draw_text(c, "¿20 h DORMIDO?", cx, cy + r + 110, 70, GOLD)
        for j in range(3):
            u = (t * .6 + j / 3) % 1
            draw_text(c, "z", cx + 200 + 90 * u, cy - 260 - 200 * u, 50 + 70 * u, with_alpha(WHITE, 1 - u), shadow=False)
    if sid == "cta":
        a = ease_out(clamp(lt / .5))
        rect(c, 120, 1580, W - 240, 120, with_alpha(0xFF1B2A55, a), 30)
        draw_text(c, "BEBÉ: 16 h · TÚ: 8 h", W / 2, 1660, 50, with_alpha(WHITE, a), shadow=False)


V4301 = dict(slug="4301_top5_duerme_mas", accent=GOLD, drone=0.02, scene=s_more, mood="misterio", music=0.035, voices=K.VOICES,
             send="AL MÁS DORMILÓN QUE CONOZCAS", dare=("s2", "MÁNDASELO AL DORMILÓN", 1840),
             rehook=("s3", "EL Nº 2 TE VA A SORPRENDER"), reveal=("s4", "EL Nº 1"),
             sfx=[("s1", .8, "click", .2), ("s2", .8, "click", .2), ("s3", .8, "click", .2), ("s4", .8, "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿Qué animal duerme más horas al día? El número uno casi no está despierto.",
         cap="¿Qué animal duerme *MÁS*?", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="Número cinco: el mono nocturno, con diecisiete horas.",
         cap="5. Mono nocturno: | *17 horas*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Cuatro, la pitón, con dieciocho. Y tres, el armadillo gigante, un poquito más.",
         cap="3. Armadillo gigante: | *18,1 horas*", hold=0.25),
    dict(id="s3", who="nar", cut=True, say="El número dos es la zarigüeya, con más de diecinueve horas al día.",
         cap="2. *ZARIGÜEYA*: | 19,4 horas", hold=0.25),
    dict(id="s4", who="nar", cut=True, say="Y el número uno es el murciélago marrón: casi veinte horas dormido.",
         cap="1. *EL MURCIÉLAGO*: | 19,9 horas", hold=0.35),
    dict(id="cta", who="nar", cut=True, say="Un bebé duerme dieciséis. Mándaselo al más dormilón que conozcas.",
         cap="Mándaselo al *DORMILÓN*"),
])


def ov_more(c, t, P):
    sid, lt, d = seg(P, t)
    if sid in ("s1", "s4") and lt > 1.4:
        K.tag(c, W / 2, 1840, "U. WASHINGTON · TABLA DE SUEÑO ANIMAL", lt - 1.4, accent=WHITE, size=28)


# ============================ 4302 NOTICIA: las gorilas que hicieron de escalera
def gorilla(c, x, y, s, pose="stand", reach=0.0, a=1.0, silver=False):
    """Gorila de perfil mirando a la derecha. pose: 'four' (a cuatro patas, lomo plano) o 'stand' (erguida, brazos hacia arriba con reach 0–1)."""
    col = with_alpha(0xFF2A2724, a); hi = with_alpha(0xFF56504A, a)
    if pose == "four":
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 110 * s, y - 150 * s, 220 * s, 100 * s), 50 * s, 50 * s), fill(col))
        if silver:
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 80 * s, y - 150 * s, 140 * s, 30 * s), 15 * s, 15 * s), fill(hi))
        for dx in (-85, -45, 60, 95):
            c.drawLine(x + dx * s, y - 70 * s, x + (dx + 6) * s, y, stroke(col, 30 * s))
        c.drawCircle(x + 120 * s, y - 120 * s, 42 * s, fill(col))
        c.drawCircle(x + 140 * s, y - 128 * s, 6 * s, fill(with_alpha(0xFFE8D7B0, a)))
    else:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 55 * s, y - 230 * s, 110 * s, 170 * s), 50 * s, 50 * s), fill(col))
        for dx in (-25, 25):
            c.drawLine(x + dx * s, y - 80 * s, x + dx * s, y, stroke(col, 34 * s))
        hx, hy = x + 10 * s, y - 265 * s
        c.drawCircle(hx, hy, 40 * s, fill(col))
        c.drawCircle(hx + 22 * s, hy - 6 * s, 6 * s, fill(with_alpha(0xFFE8D7B0, a)))
        ang = math.radians(lerp(215, 282, reach))
        for k, off in enumerate((-30, 30)):
            sx, sy = x + off * s, y - 210 * s
            L = 150 * s
            aa = ang + (k * .1 if reach > .5 else k * .9)
            ex = sx + L * math.cos(aa); ey = sy + L * math.sin(aa)
            c.drawLine(sx, sy, ex, ey, stroke(col, 28 * s))


def enclosure(c, t, P, sid, lt):
    vgrad(c, 0xFF8FD3F0, 0xFFE9F6D8)
    for i in range(3):  # nubes
        x = (200 + i * 380 + t * 18) % (W + 300) - 150
        for k in range(3):
            c.drawCircle(x + k * 60, 330 + i * 60 + (k % 2) * -20, 55, fill(0xCCFFFFFF))
    c.drawRect(skia.Rect.MakeXYWH(0, 1520, W, H - 1520), fill(0xFF6FA34A))
    c.drawRect(skia.Rect.MakeXYWH(0, 1520, W, 18), fill(0xFF4F7F33))


TRUNK_X, GROUND = 760, 1520
PX_PER_M = 146  # la PUNTA de la rama está a 4,5 m: 657 px sobre el suelo
TIP_Y = GROUND - 4.5 * PX_PER_M
BRANCH_Y = TIP_Y - 110  # arranque de la rama en el tronco
assert 840 < TIP_Y < 880


def tree(c, t, broke=0.0, zap=0.0):
    c.drawRect(skia.Rect.MakeXYWH(TRUNK_X - 45, BRANCH_Y - 240, 90, GROUND - BRANCH_Y + 240), fill(0xFF6B4423))
    for k in range(5):
        c.drawCircle(TRUNK_X + (k - 2) * 120, BRANCH_Y - 260 + (k % 2) * 50, 150, fill(0xFF3D8B3D))
    # barrera eléctrica alrededor del tronco
    by = GROUND - 330
    c.drawRect(skia.Rect.MakeXYWH(TRUNK_X - 75, by, 150, 200), fill(0x55FFD400))
    for k in range(4):
        c.drawLine(TRUNK_X - 75, by + 20 + k * 50, TRUNK_X + 75, by + 20 + k * 50, stroke(0xFFFFD400, 6))
    if zap > 0:
        r = random.Random(int(t * 20))
        for k in range(6):
            x1, y1 = TRUNK_X + r.uniform(-80, 80), by + r.uniform(0, 200)
            c.drawLine(x1, y1, x1 + r.uniform(-40, 40), y1 + r.uniform(-40, 40), stroke(with_alpha(0xFFFFFFA0, zap), 5))
        K.emoji(c, "⚡", TRUNK_X + 120, by + 40, 90, alpha=zap)
    # rama baja (la que quieren), sale hacia la izquierda
    bx0 = TRUNK_X - 45
    bend = broke
    ex, ey = bx0 - 260, TIP_Y + 40 * bend
    if broke < 1:
        c.drawLine(bx0, BRANCH_Y, ex, ey, stroke(0xFF6B4423, 22))
        for k in range(4):
            c.drawCircle(ex + 40 + k * 45, ey - 30 + (k % 2) * 20, 38, fill(0xFF4CAF50))


def s_gor(c, t, P, V):
    sid, lt, d = seg(P, t)
    enclosure(c, t, P, sid, lt)
    rock_x = 470
    c.drawOval(skia.Rect.MakeXYWH(rock_x - 150, GROUND - 120, 300, 160), fill(0xFF8D8A84))
    c.drawOval(skia.Rect.MakeXYWH(rock_x - 120, GROUND - 112, 200, 40), fill(0x33FFFFFF))
    top = GROUND - 100
    if sid == "h":
        tree(c, t)
        gorilla(c, 230 + 6 * math.sin(t * 2), GROUND + 10, 1.2, "stand", .1)
        gorilla(c, 480, GROUND + 10, 1.1, "four")
        # miradas de reojo: rayo de 'no nos llevamos bien'
        K.emoji(c, "😒", 240, GROUND - 470, 100)
        K.emoji(c, "😤", 620, GROUND - 300, 100)
        draw_text(c, "¿QUÉ HACEN?", W / 2, 1720, 74, GOLD)
    elif sid == "s1":
        tree(c, t, zap=.6 + .4 * math.sin(t * 20))
        gorilla(c, 400 + 60 * math.sin(lt * 1.5), GROUND + 10, 1.2, "stand", .7 + .3 * math.sin(t * 3))
        draw_text(c, "BARRERA ELÉCTRICA", TRUNK_X, GROUND - 360, 40, 0xFF2A2724, shadow=False)
    elif sid in ("s2", "s3", "s4", "cta"):
        prog = clamp(lt / 1.6) if sid == "s2" else 1.0
        tree(c, t, broke=clamp((lt - 2.0) / .5) if sid == "s3" else (1.0 if sid in ("s4", "cta") else 0.0))
        # Lisha a cuatro patas sobre la roca
        gorilla(c, rock_x, top + 10, 1.1, "four", silver=True)
        draw_text(c, "LISHA", rock_x, top + 120, 40, WHITE)
        # Amelia: llega andando y se sube al lomo
        lomo = top - 152
        if sid == "s2":
            ax = lerp(150, rock_x - 10, ease_io(lt / 1.4)); ay = lerp(GROUND + 10, lomo, ease_io((lt - 1.4) / 1.0))
            reach = 0.2
        else:
            ax, ay = rock_x - 10, lomo
            reach = ease_io(lt / 1.2) if sid == "s3" else 1.0
        gorilla(c, ax, ay, 1.2, "stand", reach)
        draw_text(c, "AMELIA", ax - 160, ay - 200, 40, WHITE)
        if sid == "s3":
            # regla de altura
            c.drawLine(140, GROUND, 140, TIP_Y, stroke(GOLD, 8))
            for m in range(6):
                yy = GROUND - m * PX_PER_M
                if yy >= TIP_Y - 1:
                    c.drawLine(140, yy, 175, yy, stroke(GOLD, 6))
                    draw_text(c, f"{m} m", 230, yy + 14, 34, GOLD, shadow=False)
            k = clamp((lt - 2.0) / .4)
            draw_text(c, "4,5 m", 150, TIP_Y - 30, 64, GOLD, alpha=max(.3, k))
            c.drawLine(140, TIP_Y, ax - 20, TIP_Y, stroke(with_alpha(GOLD, .6), 4))
            if lt > 2.0:  # la rama en la mano
                hx_, hy_ = ax - 40, TIP_Y - 10
                c.drawLine(hx_, hy_, hx_ - 200, hy_ - 60, stroke(0xFF6B4423, 18))
                for q in range(3):
                    c.drawCircle(hx_ - 200 + q * 45, hy_ - 80 + q * 10, 36, fill(0xFF4CAF50))
        if sid == "s4":
            # tres claquetas de cámara de seguridad
            for j, yr in enumerate(["2021", "2024", "2025"]):
                k = ease_out(clamp((lt - .3 - j * .5) / .4))
                x = 210 + j * 330
                rect(c, x - 140, 860, 280, 170, with_alpha(0xFF111111, .85 * k), 20)
                c.drawCircle(x - 105, 895, 10, fill(with_alpha(RED, k * (.5 + .5 * math.sin(t * 8)))))
                draw_text(c, "REC", x - 60, 905, 30, with_alpha(RED, k), shadow=False)
                draw_text(c, yr, x, 990, 64, with_alpha(WHITE, k), shadow=False)
        if sid == "cta":
            K.emoji(c, "❤️", rock_x - 10, lomo - 420 + 10 * math.sin(t * 3), 110)


V4302 = dict(slug="4302_gorilas_escalera", accent=GOLD, drone=0.02, scene=s_gor, mood="luz", music=0.035, voices=K.VOICES,
             send="A TU HERMANO O TU HERMANA", dare=("s2", "MÁNDASELO A TU HERMANA", 1840),
             rehook=("s4", "Y NO FUE SOLO UNA VEZ"), reveal=("s3", "LO QUE HICIERON"),
             sfx=[("s1", .3, "click", .2), ("s3", 2.0, "bell", .18)], segs=[
    dict(id="h", who="nar", say="Estas gorilas son hermanas y no se llevan bien. Pero mira lo que hicieron.",
         cap="Hermanas que *NO SE LLEVAN BIEN*", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="Querían una rama, pero el tronco tenía una barrera eléctrica.",
         cap="El tronco: | *ELECTRIFICADO*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Entonces Lisha se puso a cuatro patas sobre una roca, y Amelia se subió a su espalda.",
         cap="Una hace de *ESCALERA*", hold=0.2),
    dict(id="s3", who="nar", cut=True, say="Desde ahí se estiró, y arrancó una rama a unos cuatro metros y medio de altura.",
         cap="Rama a *4,5 METROS*", hold=0.4),
    dict(id="s4", who="nar", cut=True, say="Las cámaras del zoo lo grabaron tres veces. Y la última, fue Lisha la que se ofreció.",
         cap="Grabado *3 VECES*", hold=0.25),
    dict(id="cta", who="nar", cut=True, say="Lo publicó esta semana la Universidad de Tel Aviv. Mándaselo a tu hermana: ¿tú harías de escalera?",
         cap="¿Harías de *ESCALERA*? | *COMENTA*"),
])


def ov_gor(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s2" and lt > 1.4:
        K.tag(c, W / 2, 1840, "SAFARI DE RAMAT GAN · ISRAEL", lt - 1.4, accent=WHITE, size=30)
    if sid == "cta" and lt > .6:
        K.tag(c, W / 2, 1840, "U. TEL AVIV · REVISTA PRIMATES · DIC 2026", lt - .6, accent=WHITE, size=28)


# ============================ 4303 MITO: ¿Coca-Cola vistió de rojo a Papá Noel?
def santa(c, x, y, s, t, a=1.0, red=True, sepia=0.0):
    suit = 0xFFD7263D if red else 0xFF3E7D3A
    if sepia:
        suit = 0xFF9A5B3A
    col = with_alpha(suit, a); wh = with_alpha(0xFFF7F3EA, a); sk = with_alpha(0xFFF2C6A0, a)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 95 * s, y - 170 * s, 190 * s, 200 * s), 80 * s, 80 * s), fill(col))
    c.drawRect(skia.Rect.MakeXYWH(x - 95 * s, y - 70 * s, 190 * s, 26 * s), fill(with_alpha(0xFF222222, a)))
    c.drawRect(skia.Rect.MakeXYWH(x - 16 * s, y - 72 * s, 32 * s, 30 * s), fill(with_alpha(GOLD, a)))
    c.drawCircle(x, y - 215 * s, 55 * s, fill(sk))
    beard = skia.Path(); beard.moveTo(x - 58 * s, y - 210 * s); beard.quadTo(x, y - 60 * s, x + 58 * s, y - 210 * s); beard.close()
    c.drawPath(beard, fill(wh))
    c.drawCircle(x - 18 * s, y - 228 * s, 6 * s, fill(with_alpha(INK, a))); c.drawCircle(x + 18 * s, y - 228 * s, 6 * s, fill(with_alpha(INK, a)))
    hat = skia.Path(); hat.moveTo(x - 60 * s, y - 250 * s); hat.lineTo(x + 60 * s, y - 250 * s)
    hat.quadTo(x + 40 * s, y - 330 * s, x + 95 * s + 8 * s * math.sin(t * 2), y - 330 * s); hat.close()
    c.drawPath(hat, fill(col))
    c.drawRect(skia.Rect.MakeXYWH(x - 64 * s, y - 262 * s, 128 * s, 22 * s), fill(wh))
    c.drawCircle(x + 95 * s + 8 * s * math.sin(t * 2), y - 330 * s, 16 * s, fill(wh))


YEARS = [(1885, "POSTAL DE LOUIS PRANG"), (1923, "ANUNCIO DE AGUA CON GAS"), (1931, "ANUNCIO DE COCA-COLA")]
assert YEARS[2][0] - YEARS[1][0] == 8  # 'ocho años antes'


def card(c, x, y, w, h, year, label, t, k, hot=False, sepia=False):
    if k <= 0:
        return
    s = .6 + .4 * K.ease_back(clamp(k), 1.6)
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-3 + 6 * (year % 2))
    rect(c, -w / 2, -h / 2, w, h, with_alpha(0xFFEFE2C4 if sepia else 0xFFFFFFFF, k), 18)
    c.drawRect(skia.Rect.MakeXYWH(-w / 2 + 20, -h / 2 + 20, w - 40, h - 150), fill(with_alpha(0xFF203A5E, k)))
    santa(c, 0, -h / 2 + 20 + (h - 150) * .93, (h - 150) / 420, t, a=k, sepia=.6 if sepia else 0)
    draw_text(c, str(year), 0, h / 2 - 72, 66, with_alpha(RED if hot else INK, k), shadow=False)
    draw_text(c, label, 0, h / 2 - 26, 26, with_alpha(INK, .8 * k), shadow=False)
    c.restore()


def s_santa(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF0D1B3D, 0xFF050914)
    snow(c, t, 110, 5, .7)
    if sid == "h":
        K.glow(c, W / 2, 1100, 420, RED, .45)
        santa(c, W / 2, 1300, 1.6, t)
        draw_text(c, "¿ROJO POR UN ANUNCIO?", W / 2, 1520, 64, GOLD)
    elif sid == "s1":
        card(c, W / 2, 1180, 520, 620, 1931, YEARS[2][1], t, clamp(lt / .5), hot=True)
    elif sid in ("s2", "s3"):
        # línea de tiempo que va hacia atrás
        k31 = 1.0
        card(c, W / 2 + 280, 1220, 360, 440, 1931, "COCA-COLA", t, k31 * .8)
        k23 = clamp(lt / .5) if sid == "s2" else 1.0
        card(c, W / 2 - 40 if sid == "s2" else W / 2, 1160, 420, 520, 1923, "AGUA CON GAS · REVISTA LIFE", t, k23, hot=(sid == "s2"))
        if sid == "s3":
            k85 = clamp((lt - .4) / .5)
            card(c, W / 2 - 280, 1110, 420, 520, 1885, "POSTAL NAVIDEÑA", t, k85, hot=True, sepia=True)
        y = 1610
        c.drawLine(120, y, W - 120, y, stroke(0x99FFFFFF, 6))
        for yr, xx in ((1885, 200), (1923, W / 2), (1931, W - 200)):
            c.drawCircle(xx, y, 14, fill(GOLD if (sid == "s3" or yr != 1885) else 0x55FFFFFF))
            draw_text(c, str(yr), xx, y + 60, 40, WHITE, shadow=False)
    elif sid == "s4":
        rect(c, 110, 880, W - 220, 520, 0xEEFFFFFF, 30)
        draw_text(c, "WEB DE COCA-COLA:", W / 2, 980, 44, INK, shadow=False)
        draw_text(c, "«NO CREAMOS", W / 2, 1110, 72, RED, shadow=False)
        draw_text(c, "LA LEYENDA»", W / 2, 1200, 72, RED, shadow=False)
        draw_text(c, "pero su anuncio de 1931 la hizo famosa", W / 2, 1310, 34, 0xFF444444, shadow=False)
    else:
        santa(c, W / 2, 1150, 1.1, t)
        K.emoji(c, "🗣️", W / 2 - 300, 1000 + 8 * math.sin(t * 4), 140)
        draw_text(c, "«ES DE COCA-COLA»", W / 2 - 40, 820, 54, GOLD)


V4303 = dict(slug="4303_mito_papa_noel_rojo", accent=RED, drone=0.02, scene=s_santa, mood="luz", music=0.035, voices=K.VOICES,
             send="AL CUÑADO QUE LO CUENTA EN NAVIDAD", dare=("s1", "MÁNDASELO A TU CUÑADO", 1840),
             vote=("s2", ("SÍ", "NO"), 1, 1770), rehook=("s3", "Y HAY UNO AÚN MÁS VIEJO"), reveal=("s2", "LA RESPUESTA"),
             sfx=[("s2", .5, "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿Papá Noel viste de rojo por culpa de Coca-Cola? Vota antes de verlo.",
         cap="¿Coca-Cola lo vistió de *ROJO*?", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="Mucha gente lo cree, por un anuncio de Coca-Cola de mil novecientos treinta y uno.",
         cap="*1931*: | el anuncio famoso", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Pero ocho años antes, una marca de agua con gas ya lo sacaba vestido de rojo en una revista.",
         cap="*1923*: | ya iba de *ROJO*", hold=0.35),
    dict(id="s3", who="nar", cut=True, say="Y en mil ochocientos ochenta y cinco ya había postales de Navidad con Papá Noel de rojo.",
         cap="*1885*: | postal con traje rojo", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Hasta la propia Coca-Cola lo dice en su web: ellos no crearon la leyenda.",
         cap="Coca-Cola: | *NO LO INVENTAMOS*", hold=0.25),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien lo cuenta cada año en la cena de Navidad.",
         cap="Mándaselo al que | *LO CUENTA EN LA CENA*"),
])


def ov_santa(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s2" and lt > 1.6:
        K.tag(c, W / 2, 1840, "WHITE ROCK · REVISTA LIFE · 13/12/1923", lt - 1.6, accent=WHITE, size=28)
    if sid == "s4" and lt > .8:
        K.tag(c, W / 2, 1840, "COCA-COLA.COM · 'DID COCA-COLA CREATE SANTA?'", lt - .8, accent=WHITE, size=26)


# ============================ 4304 ¿QUÉ HARÍAS TÚ? Monty Hall con monigote
def monty_sim(n=200000, seed=1):
    r = random.Random(seed); stay = swap = 0
    for _ in range(n):
        car = r.randrange(3); pick = r.randrange(3)
        opened = next(d for d in range(3) if d != pick and d != car)
        other = next(d for d in range(3) if d != pick and d != opened)
        stay += pick == car; swap += other == car
    return stay / n, swap / n


_st, _sw = monty_sim()
assert abs(_st - 1 / 3) < .01 and abs(_sw - 2 / 3) < .01, (_st, _sw)

DOOR_X = [W / 2 - 330, W / 2, W / 2 + 330]
DOOR_Y, DOOR_W, DOOR_H = 900, 270, 460
DCOL = [0xFFE0473F, 0xFF3F7FE0, 0xFF3FB86A]


def door(c, i, open_k, inside, t, mark=None, dim=1.0, x=None, y=None, s=1.0):
    x = DOOR_X[i] if x is None else x; y = DOOR_Y if y is None else y
    w, h = DOOR_W * s, DOOR_H * s
    rect(c, x - w / 2 - 12 * s, y - 12 * s, w + 24 * s, h + 12 * s, with_alpha(0xFF2B1D12, dim), 10 * s)
    rect(c, x - w / 2, y, w, h, with_alpha(0xFF0E0E14, dim), 6 * s)
    if open_k > .05 and inside:
        K.emoji(c, inside, x, y + h * .62, 170 * s, alpha=clamp(open_k * 1.5) * dim)
    ww = w * (1 - .85 * open_k)
    rect(c, x - w / 2, y, ww, h, with_alpha(DCOL[i], dim), 6 * s)
    if ww > w * .3:
        draw_text(c, str(i + 1), x - w / 2 + ww / 2, y + h * .45, 120 * s * ww / w, with_alpha(WHITE, dim), shadow=False)
        c.drawCircle(x - w / 2 + ww - 26 * s, y + h * .55, 10 * s, fill(with_alpha(GOLD, dim)))
    if mark:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2 - 20 * s, y - 20 * s, w + 40 * s, h + 30 * s), 16 * s, 16 * s), stroke(mark, 10 * s))


def stick(c, x, y, s, t, point=None, mic=True, a=1.0):
    """Monigote presentador (decisión de Carlos 29/11: vuelven como una opción más). point=(x,y) a donde señala."""
    col = with_alpha(0xFFF5F5F5, a); sk = stroke(col, 12 * s)
    hy = y - 230 * s + 5 * s * math.sin(t * 2.4)
    c.drawCircle(x, hy, 42 * s, fill(col))
    c.drawCircle(x - 14 * s, hy - 6 * s, 5 * s, fill(with_alpha(INK, a))); c.drawCircle(x + 14 * s, hy - 6 * s, 5 * s, fill(with_alpha(INK, a)))
    c.drawArc(skia.Rect.MakeXYWH(x - 16 * s, hy + 2 * s, 32 * s, 20 * s), 10, 160, False, stroke(with_alpha(INK, a), 4 * s))
    neck, hip = (x, y - 185 * s), (x, y - 70 * s)
    c.drawLine(*neck, *hip, sk)
    c.drawLine(*hip, x - 34 * s, y, sk); c.drawLine(*hip, x + 34 * s, y, sk)
    c.drawLine(x - 40 * s, y - 185 * s, x + 40 * s, y - 185 * s, stroke(with_alpha(RED, a), 10 * s))  # pajarita
    if point:
        dx, dy = point[0] - x, point[1] - (y - 165 * s); L = math.hypot(dx, dy) or 1
        c.drawLine(x, y - 165 * s, x + dx / L * 110 * s, y - 165 * s + dy / L * 110 * s, sk)
    else:
        c.drawLine(x, y - 165 * s, x + 70 * s, y - 120 * s + 10 * s * math.sin(t * 3), sk)
    mx, my = x - 60 * s, y - 150 * s
    c.drawLine(x, y - 165 * s, mx, my, sk)
    if mic:
        c.drawLine(mx, my, mx - 10 * s, my - 40 * s, stroke(with_alpha(0xFF555555, a), 8 * s))
        c.drawCircle(mx - 12 * s, my - 48 * s, 14 * s, fill(with_alpha(0xFF888888, a)))


def s_monty(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF2A0D3D, 0xFF0A0614)
    for i in range(12):  # focos del plató
        a = .12 + .08 * math.sin(t * 2 + i)
        x = (i + .5) * W / 12
        c.drawCircle(x, 300, 18, fill(with_alpha(GOLD, .6 + .4 * math.sin(t * 4 + i))))
        p = skia.Path(); p.moveTo(x, 300); p.lineTo(x - 80, 900); p.lineTo(x + 80, 900); p.close()
        c.drawPath(p, fill(with_alpha(0xFFFFF1C4, a * .25)))
    c.drawRect(skia.Rect.MakeXYWH(0, DOOR_Y + DOOR_H, W, H), fill(0xFF1A1026))
    host_pt = None
    if sid == "h":
        for i in range(3):
            door(c, i, 0, None, t)
        K.emoji(c, "🚗", W / 2, 760 + 10 * math.sin(t * 3), 130)
        draw_text(c, "?", W / 2 + 110, 760, 90, GOLD)
    elif sid == "s1":
        pick_k = clamp(lt / .6)
        open3 = ease_io((lt - 2.2) / .8)
        for i in range(3):
            door(c, i, open3 if i == 2 else 0, "🐐" if i == 2 else None, t, mark=with_alpha(CYAN, pick_k) if i == 0 else None)
        draw_text(c, "TÚ", DOOR_X[0], DOOR_Y - 40, 56, with_alpha(CYAN, pick_k))
        host_pt = (DOOR_X[2], DOOR_Y + 200) if lt > 1.8 else None
    elif sid == "s2":
        for i in range(3):
            door(c, i, 1 if i == 2 else 0, "🐐" if i == 2 else None, t, mark=CYAN if i == 0 else None, dim=.45 if i == 2 else 1)
        k = .5 + .5 * math.sin(t * 5)
        draw_text(c, "¿QUEDARTE?", DOOR_X[0], DOOR_Y - 40, 46, with_alpha(CYAN, .6 + .4 * k))
        draw_text(c, "¿CAMBIAR?", DOOR_X[1], DOOR_Y - 40, 46, with_alpha(GOLD, 1 - .4 * k))
        host_pt = (W / 2, DOOR_Y + 100)
    elif sid == "s3":
        o = ease_io((lt - .3) / .8)
        for i in range(3):
            door(c, i, 1 if i == 2 else o, {0: "🐐", 1: "🚗", 2: "🐐"}[i], t, mark=GOLD if i == 1 else None, dim=.45 if i == 2 else 1)
        # barra de 1/3 frente a 2/3
        y = 1500
        for j, (lab, frac, col) in enumerate((("QUEDARTE", 1 / 3, CYAN), ("CAMBIAR", 2 / 3, GOLD))):
            yy = y + j * 90
            k = ease_out(clamp((lt - .8 - j * .3) / .6))
            draw_text(c, lab, 140, yy + 16, 40, col, align="left", shadow=False)
            rect(c, 420, yy - 20, 500, 44, 0x33FFFFFF, 22)
            rect(c, 420, yy - 20, 500 * frac * k, 44, col, 22)
            draw_text(c, "1/3" if j == 0 else "2/3", 960, yy + 16, 44, col, align="right", shadow=False)
    elif sid == "s4":
        # las 3 partidas posibles eligiendo la 1: cambiar gana en 2
        cases = [0, 1, 2]  # dónde está el coche
        for r_, car in enumerate(cases):
            k = ease_out(clamp((lt - r_ * .5) / .4))
            if k <= 0:
                continue
            y = 820 + r_ * 300
            for i in range(3):
                inside = "🚗" if i == car else "🐐"
                opened = next(dd for dd in range(3) if dd != 0 and dd != car)
                door(c, i, 1.0, inside, t, x=200 + i * 200, y=y, s=.42, dim=k * (.4 if i == opened else 1))
            win = "QUEDARTE" if car == 0 else "CAMBIAR"
            draw_text(c, "GANA", 850, y + 70, 36, with_alpha(WHITE, k), shadow=False)
            draw_text(c, win, 850, y + 130, 46, with_alpha(CYAN if car == 0 else GOLD, k), shadow=False)
    else:
        for i in range(3):
            door(c, i, 0, None, t, mark=GOLD if i == 1 else None)
        K.emoji(c, "🤔", W / 2, 760 + 8 * math.sin(t * 3), 140)
    if sid not in ("s3", "s4"):
        stick(c, W - 130, DOOR_Y + DOOR_H + 250, 1.0, t, point=host_pt)


V4304 = dict(slug="4304_que_harias_tres_puertas", accent=GOLD, drone=0.02, scene=s_monty, mood="misterio", music=0.035, voices=K.VOICES,
             send="AL AMIGO QUE DICE QUE DA IGUAL", dare=("s1", "MÁNDASELO A TU AMIGO LISTO", 1840),
             vote=("s3", ("ME QUEDO", "CAMBIO"), 1, 1770), rehook=("s4", "¿POR QUÉ? MIRA ESTO"), reveal=("s3", "LA RESPUESTA"),
             sfx=[("s1", 2.2, "click", .2), ("s3", .3, "bell", .18)], segs=[
    dict(id="h", who="nar", say="Detrás de una de estas puertas hay un coche. ¿Qué harías tú?",
         cap="¿Qué harías *TÚ*?", hold=0.15),
    dict(id="s1", who="nar", cut=True, say="Eliges la puerta uno. El presentador, que sabe dónde está el coche, abre la tres: una cabra.",
         cap="Abre la 3: | *UNA CABRA*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Y te pregunta: ¿te quedas con la uno, o cambias a la dos?",
         cap="¿Te *QUEDAS* | o *CAMBIAS*?", hold=0.5),
    dict(id="s3", who="nar", cut=True, say="Casi todo el mundo se queda. Pero si cambias, ganas dos de cada tres veces.",
         cap="Si cambias: | *2 DE CADA 3*", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Tu puerta acierta una de cada tres. Las otras dos, el coche está en la que él no abre.",
         cap="Tu puerta: *1/3* | La otra: *2/3*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a tu amigo que dice que da igual, y comenta: ¿tú cambiarías?",
         cap="¿Tú *CAMBIARÍAS*? | *COMENTA*"),
])


def ov_monty(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s3" and lt > 3.0:
        K.tag(c, W / 2, 1840, "PROBLEMA DE MONTY HALL · SIMULADO 200.000 VECES", lt - 3.0, accent=WHITE, size=26)


VIDEOS = {"4301": V4301, "4302": V4302, "4303": V4303, "4304": V4304}
OVS = {"4301": ov_more, "4302": ov_gor, "4303": ov_santa, "4304": ov_monty}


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
