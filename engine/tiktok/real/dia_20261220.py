"""Producción 20/12/2026 — RETO 10.000, día 21 (domingo). Todo 2D salvo la ciudad. Voz: core.VOICES (supertonicR:5); Hugging Face sigue con 403.
LECTURA 19/12: LA CITA DE NOCHEBUENA = 26 envíos, 16 guardados y 2.777 de alcance (RÉCORD de alcance y vistas, 3.192): el vídeo que se manda A UNA PERSONA CONCRETA con un
  encargo ('escríbele: a las 9') rompe el techo de ~1.400. El truco de los calcetines (todos obtienen lo mismo) se quedó en 1 envío: lo que se envía es una respuesta ÚNICA.
MEJORA DEL DÍA (motor v61): `phone_call()` (llamada entrante que vibra), `calc()` (calculadora que se teclea sola), `placecard()` (tarjetón de mesa con nombre en blanco),
  `pointer()` (flecha-mano que duda entre dos) y TRAIN en la ciudad (tren con los asientos que faltan).
  5801 EXPLOTAR · EVENTO CERCANO + MENSAJE QUE SE EXPLICA SOLO AL RECIBIRLO: tu primera llamada si toca el Gordo. Sorteo: martes 22/12/2026, 9:00, Teatro Real (Vozpópuli 16/12/2026). Sin cifras ni invitación a jugar.
  5802 EXPLORAR · TOP 5 de personas de la cena de Nochebuena, con giro emotivo en el nº 1 (humor, sin datos).
  5803 EXPLOTAR · MENTALISMO CON RESPUESTA ÚNICA: ((d·20+3)·5+m)−15 = 100d+m (assert con las 366 fechas).
  5804 EXPLORAR · ¿QUIÉN DE LOS DOS? Juego de señalar a la vez."""
import math, sys, random, datetime
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K
from core import W, H, WHITE, INK, clamp, lerp, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, vgrad, stars, snow
from dia_20261208 import ring
from dia_20261215 import town
from dia_20261217 import pop
from dia_20261218 import mix, bar, vortex
OUT = "/home/claude/tiktok/outdaily"; SR = K.SR
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB18CFF; PINK = 0xFFFF7AB8
RR = lambda x, y, w, h, r: skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
def spoken(P, t): s = K.seg_at(P, t); return s["speech"][1] - s["a"]


def rays(c, t, y, col, a=.2, n=14):
    for i in range(n):
        an = i * 2 * math.pi / n + t * .4; p = skia.Path(); p.moveTo(W / 2, y); p.lineTo(W / 2 + 1500 * math.cos(an), y + 1500 * math.sin(an)); p.lineTo(W / 2 + 1500 * math.cos(an + .2), y + 1500 * math.sin(an + .2)); p.close(); c.drawPath(p, fill(with_alpha(col, a)))


def confetti(c, u, seed=3, n=60, y0=1250):
    q = random.Random(seed)
    for i in range(n):
        a = q.uniform(-2.9, -.25); v = q.uniform(500, 1500); x = W / 2 + v * math.cos(a) * u; y = y0 + v * math.sin(a) * u + 800 * u * u
        if u > 0: c.save(); c.translate(x, y); c.rotate(u * 300 + i * 40); rect(c, -12, -7, 24, 14, (RED, GOLD, GREEN, CYAN, PINK)[i % 5]); c.restore()


# ============================ 5801 TU PRIMERA LLAMADA
def balls(c, t, n=34, a=1.0):
    """bolas de madera del bombo, cayendo."""
    q = random.Random(22)
    for i in range(n):
        x = q.uniform(0, W); r = q.uniform(26, 46); y = (q.uniform(0, 2100) + t * q.uniform(170, 420)) % 2100 - 60; col = (0xFFD9A35C, 0xFFE6B878, 0xFFC98B45)[i % 3]
        c.drawCircle(x, y, r, fill(with_alpha(col, a))); c.drawCircle(x - r * .3, y - r * .3, r * .3, fill(with_alpha(WHITE, .35 * a))); c.drawCircle(x, y, r * .55, stroke(with_alpha(0xFF6B3F14, .5 * a), 3))


def phone_call(c, x, y, s, t, name, em, sub, buzz=1.0, col=GREEN):
    """v61: móvil con llamada; vibra a ráfagas y suelta ondas."""
    on = (t * 1.1) % 1 < .6; dx = buzz * (9 * math.sin(t * 75) if on else 0)
    c.save(); c.translate(x + dx, y); c.rotate(buzz * (2.2 * math.sin(t * 60) if on else 0)); c.scale(s, s)
    for i in range(3):
        q = (t * .9 + i / 3) % 1; c.drawRRect(RR(-330 - 130 * q, -520 - 130 * q, 660 + 260 * q, 1040 + 260 * q, 100 + 60 * q), stroke(with_alpha(col, .55 * (1 - q)), 12))
    rect(c, -330, -520, 660, 1040, 0xFF05070D, 86); rect(c, -306, -496, 612, 992, 0xFF1A2452, 66); rect(c, -90, -478, 180, 34, 0xFF05070D, 17)
    K.glow(c, 0, -160, 300, col, .5); c.drawCircle(0, -160, 165, fill(0xFF33449A)); c.drawCircle(0, -160, 165, stroke(WHITE, 8)); K.emoji(c, em, 0, -160, 215 + 10 * math.sin(t * 5))
    f = K.font(70, K.TF_XBOLD); sc = min(1, 560 / K.text_w(name, f)); draw_text(c, name, 0, 110, 70 * sc, WHITE, shadow=False); draw_text(c, sub, 0, 175, 42, col, shadow=False)
    for xx, cc, r in ((-150, RED, 135), (150, GREEN, 0)):
        c.drawCircle(xx, 350, 84 + (9 * math.sin(t * 10) if r == 0 else 0), fill(cc)); K.emoji(c, "📞", xx, 350, 88, rot=r + (14 * math.sin(t * 22) if r == 0 else 0))
    c.restore()


CAND = ["👵", "👩", "👨", "👦", "👧", "🧔", "👴", "👱"]


def s_gordo(c, t, P, V):
    sid, lt, d = seg(P, t)
    if sid == "h":
        vgrad(c, 0xFF8A1020, 0xFF2A0410); rays(c, t, 1240, GOLD, .16); balls(c, t)
        phone_call(c, W / 2, 1270, .98, t, "¿A QUIÉN?", CAND[int(t * 7) % 8], "LLAMANDO…"); return
    if sid == "s1":
        vgrad(c, 0xFF1C2E6E, 0xFF080C22); balls(c, t, 14, .5); k = clamp((lt - .55) / .35)
        for i, x in enumerate((300, 780)):
            K.emoji(c, "🛋", W / 2, 1380, 620) if i == 0 else None
        K.emoji(c, "👩", 400, 1180 + 10 * math.sin(t * 4), 270); K.emoji(c, "👨", 690, 1180 + 10 * math.sin(t * 4 + 1), 270)
        if k > 0: kk = K.ease_back(k, 1.7); [c.drawLine(540 - 330 * kk * sx, 1210 - 330 * kk, 540 + 330 * kk * sx, 1210 + 330 * kk, stroke(RED, 46)) for sx in (1, -1)]
        bar(c, "ESA YA ESTÁ AL LADO", 1690, 70, WHITE, INK, clamp((lt - .9) / .3)); return
    if sid == "s2":
        vgrad(c, 0xFF3A1A6E, 0xFF0C0620); K.glow(c, W / 2, 1180, 620, GOLD, .6); kk = K.ease_back(clamp(lt / .4), 1.5)
        K.emoji(c, "😭", W / 2 + 6 * math.sin(t * 30), 1180 + 10 * math.sin(t * 9), 520 * kk, rot=5 * math.sin(t * 7)); K.emoji(c, "📱", W / 2 + 290, 1280, 290 * kk, rot=-14 + 5 * math.sin(t * 20))
        for i in range(10):
            q = (t * .9 + i * .1) % 1; x = W / 2 + (-1 if i % 2 else 1) * (110 + 190 * q); y = 1200 + 480 * q * q; K.emoji(c, "💧", x, y, 74, alpha=1 - q)
        if pop(c, W / 2, 1680, (lt - .7) / .3): rect(c, -400, -80, 800, 160, WHITE, 44); draw_text(c, "«¡QUE NOS HA TOCADO!»", 0, 20, 54, INK, shadow=False); c.restore()
        return
    if sid in ("s3", "s4"):
        vgrad(c, 0xFF0E5A50, 0xFF04201E); rect(c, 90, 740, 900, 1010, 0xFF0B0D14, 70); rect(c, 114, 764, 852, 962, 0xFFE7DED2, 52); rect(c, 114, 764, 852, 130, 0xFF1F6F5C, 52); rect(c, 114, 840, 852, 54, 0xFF1F6F5C)
        me = sid == "s3"; draw_text(c, "ESA PERSONA" if me else "QUIEN TE LO MANDÓ", W / 2 + 40, 850, 58, WHITE, shadow=False); K.emoji(c, "❤" if me else "👤", 200, 828, 76)
        x = 620 if me else 460; col = 0xFFD6F5C0 if me else WHITE
        fly = ease_io(clamp((lt - .1) / .45))
        c.save(); c.translate(0, 500 * (1 - fly) if me else 0); c.scale(1, 1)
        if pop(c, x, 1150, .3 + lt / .3):
            rect(c, -300, -200, 600, 400, col, 36); rect(c, -280, -180, 560, 360, 0xFF8A1020, 28); c.save(); c.clipRRect(RR(-280, -180, 560, 360, 28), True); c.translate(-W / 2, -1150); rays(c, t, 1150, GOLD, .25); balls(c, t, 110); c.restore()
            c.drawCircle(0, 0, 74 + 5 * math.sin(t * 6), fill(with_alpha(WHITE, .92))); p = skia.Path(); p.moveTo(-22, -36); p.lineTo(42, 0); p.lineTo(-22, 36); p.close(); c.drawPath(p, fill(RED)); c.restore()
        c.restore()
        if me:
            if lt > d * .5: draw_text(c, "✓✓", 850, 1395, 1, WHITE, shadow=False)
            if pop(c, 400, 1520, (lt - d * .55) / .25): rect(c, -210, -75, 420, 150, WHITE, 34); draw_text(c, "¿Y esto? 🤔"[:8], -40, 22, 66, INK, shadow=False); K.emoji(c, "🤔", 140, 0, 84); c.restore()
        else:
            if pop(c, W / 2, 1560, (lt - d * .5) / .3):
                s = 1 + .03 * math.sin(t * 8); c.scale(s, s); rect(c, -410, -90, 820, 180, GOLD, 50); draw_text(c, "ERES SU PRIMERA LLAMADA", 0, 18, 51, INK, shadow=False); c.restore()
            for i in range(9):
                q = (t * .5 + i / 9) % 1; K.emoji(c, "❤", 180 + (i * 197) % 720, 1750 - 900 * q, 80, alpha=math.sin(math.pi * q) * clamp((lt - d * .5) * 3))
        return
    vgrad(c, 0xFF8A1020, 0xFF2A0410); balls(c, t, 24, .8); rays(c, t, 900, GOLD, .14)
    phone_call(c, W / 2, 900, .34, t, "¡ERES TÚ!", "❤", "LLAMANDO…")


V5801 = dict(slug="5801_tu_primera_llamada", accent=GOLD, drone=0.02, scene=s_gordo, mood="luz", music=0.06, voices=K.VOICES, send="SIN EXPLICARLE NADA", rehook=None,
             sfx=[("h", x, "click", .2) for x in (.0, .12, .24, .9, 1.02, 1.14, 1.8, 1.92, 2.04)] + [("s3", .5, "bubble", .3), ("s4", .05, "bubble", .3), ("s4", 1.9, "bell", .14)], segs=[
    dict(id="h", who="nar", say="Si el martes te toca el Gordo, ¿a quién llamas primero?", cap="¿A quién *LLAMAS* primero?", hold=.5),
    dict(id="s1", who="nar", cut=True, say="No vale tu pareja, que seguro que la tienes al lado.", cap="Tu pareja *NO VALE*", hold=.4),
    dict(id="s2", who="nar", cut=True, say="Digo esa persona a la que llamarías llorando, sin poder ni hablar.", cap="La llamarías *LLORANDO*", hold=.4),
    dict(id="s3", who="nar", cut=True, say="Pues mándale este vídeo ahora, y no le expliques nada.", cap="Mándaselo *SIN EXPLICAR* nada", hold=.7),
    dict(id="s4", who="nar", cut=True, say="Y si te lo han mandado a ti, ya sabes lo que significa: eres su primera llamada.", cap="¿Te lo han mandado *A TI*?", hold=.7),
    dict(id="cta", who="nar", cut=True, say="El martes a las nueve empieza el sorteo. Díselo antes, que eso no depende de la suerte.", cap="Díselo *ANTES* del martes"),
])

# ============================ 5802 LOS CINCO DE NOCHEBUENA
WH = {5: ("🚗", "«YA ESTOY APARCANDO»", "EL QUE LLEGA TARDE", (0xFF1C4F9C, 0xFF061536), CYAN),
      4: ("💍", "«¿Y PARA CUÁNDO LA BODA?»", "QUIEN PREGUNTA", (0xFF8A2A6E, 0xFF260820), PINK),
      3: ("🦐", "«YO CASI NO TENGO HAMBRE»", "EL QUE NO CENA", (0xFFA8481A, 0xFF2E0F04), 0xFFFF9A4A),
      2: ("🚽", "«AHORA VUELVO»", "EL QUE DESAPARECE", (0xFF1E6B4A, 0xFF06241A), GREEN),
      1: ("👵", "«COMED, QUE SE ENFRÍA»", "LA QUE NO SE SIENTA", (0xFF8A1020, 0xFF2A0410), GOLD)}
FACE = {5: "🧔", 4: "👩", 3: "👨", 2: "👦", 1: "👵"}


def placecard(c, x, y, s, n, txt, k, col):
    """v61: tarjetón de mesa con el número y la línea para poner nombre."""
    if pop(c, x, y, k):
        c.scale(s, s); p = skia.Path(); p.moveTo(-400, 130); p.lineTo(400, 130); p.lineTo(430, 170); p.lineTo(-430, 170); p.close(); c.drawPath(p, fill(0x66000000)); rect(c, -400, -140, 800, 280, 0xFFFFF6E0, 26); c.drawRRect(RR(-384, -124, 768, 248, 18), stroke(col, 7))
        c.drawCircle(-290, 0, 84, fill(col)); draw_text(c, str(n), -290, 42, 120, INK, shadow=False)
        f = K.font(54, K.TF_XBOLD); sc = min(1, 520 / K.text_w(txt, f)); draw_text(c, txt, 90, -24, 54 * sc, INK, shadow=False)
        draw_text(c, "ES…", -120, 84, 46, 0xFF8A6A4A, shadow=False); c.drawLine(-60, 88, 340, 88, stroke(0xFF8A6A4A, 5)); c.restore()


def table(c, t, y=1500):
    rect(c, 0, y, W, H, 0xFFF3E6D0); rect(c, 0, y, W, 26, WHITE); rect(c, 0, y + 60, W, 14, 0xFFB3121F); rect(c, 0, y + 84, W, 5, 0xFFB3121F)
    for i in range(12):
        col = (RED, GOLD, GREEN, CYAN)[i % 4]; yy = 712 + 18 * math.sin(i * 1.3); K.glow(c, 45 + i * 90, yy, 34, col, .4 + .4 * math.sin(t * 4 + i * 2)); c.drawCircle(45 + i * 90, yy, 12, fill(col))


def s_cena(c, t, P, V):
    sid, lt, d = seg(P, t)
    if sid == "h":
        vgrad(c, 0xFF8A1020, 0xFF2A0410); table(c, t, 1430); K.glow(c, W / 2, 1150, 560, GOLD, .45)
        for i, n in enumerate((5, 4, 1, 3, 2)):
            x = 120 + i * 210; y = 1200 + (0 if i % 2 else -70) + 12 * abs(math.sin(t * 5 + i)); K.emoji(c, FACE[n], x, y, 250, rot=5 * math.sin(t * 3 + i))
            on = int(t * 4) % 5 == i; rect(c, x - 88, y - 235, 176, 92, GOLD if on else WHITE, 24); draw_text(c, "¿?" if 0 else "???", x, y - 165, 66, INK, shadow=False)
        for i, e in enumerate("🍗🍷🥖🦐🍮"): K.emoji(c, e, 120 + i * 210, 1560 + 6 * math.sin(t * 4 + i), 170)
        return
    if sid == "s1b":
        vgrad(c, 0xFF8A1020, 0xFF2A0410); K.glow(c, W / 2, 1150, 700, GOLD, .9); rays(c, t, 1150, GOLD, .2); u = ease_io(clamp(lt / .8))
        K.emoji(c, "🪑", W / 2, 1330, 620); K.emoji(c, "👵", W / 2 + 330 * (1 - u), 1090 - 120 * math.sin(math.pi * u) + 8 * math.sin(t * 3), 400, rot=10 * (1 - u))
        for i in range(10):
            q = (t * .45 + i / 10) % 1; K.emoji(c, "❤", 140 + (i * 233) % 800, 1780 - 1000 * q, 90, alpha=math.sin(math.pi * q) * clamp(lt * 2))
        bar(c, "GUÁRDALE LA SILLA", 1720, 68, GOLD, INK, clamp((lt - .8) / .3)); return
    if sid[0] == "p":
        n = int(sid[1]); em, quote, lab, bg, col = WH[n]; vgrad(c, *bg); rays(c, t, 1120, col, .10); table(c, t, 1560); ff = FACE[n]; k = K.ease_back(clamp(lt / .35 + .3), 1.5)
        if n == 5:
            for i in range(5): y = 1180 + i * 60; q = (t * 2 + i * .23) % 1; c.drawLine(W * (1 - q), y, W * (1 - q) + 160, y, stroke(0x66FFFFFF, 8))
            rect(c, 0, 1400, W, 160, 0xFF2A2E3A); [rect(c, (i * 220 - t * 700) % 1300 - 200, 1470, 120, 14, GOLD) for i in range(6)]; K.emoji(c, "🚗", 600, 1320 + 8 * math.sin(t * 22), 430); K.emoji(c, ff, 250, 1080, 300 * k, rot=6 * math.sin(t * 5)); K.emoji(c, "📱", 400, 1130, 120, rot=12)
        if n == 4:
            K.emoji(c, ff, 310, 1230, 430 * k, rot=-6 + 4 * math.sin(t * 5)); K.emoji(c, "😳", 800, 1290 + 5 * math.sin(t * 30), 330); r = (t * .7) % 1; K.emoji(c, "💍", 560 + 200 * r, 1080 - 130 * math.sin(math.pi * r), 160, rot=t * 200)
        if n == 3:
            K.emoji(c, ff, W / 2, 1180 + 12 * abs(math.sin(t * 9)), 460 * k); eat = int(clamp(lt / d) * 8.99)
            for i in range(3): q = (t * 1.7 + i / 3) % 1; K.emoji(c, "🦐", 120 + 410 * q, 1480 - 230 * q - 130 * math.sin(math.pi * q), 170 * (1 - .5 * q), rot=q * 200)
            rect(c, 700, 1010, 320, 170, 0xFF140A2E, 40); K.emoji(c, "🦐", 780, 1095, 110); draw_text(c, f"×{max(1, eat)}", 920, 1130, 100, GOLD, shadow=False)
        if n == 2:
            u = ease_io(clamp((lt - .5) / 1.0)); rect(c, 700, 900, 330, 660, 0xFFE9DCC4, 12); rect(c, 725, 925, 280, 635, 0xFF7A4A22, 8); c.drawCircle(760, 1250, 18, fill(GOLD)); rect(c, 775, 1000, 180, 110, WHITE, 16); K.emoji(c, "🚻", 865, 1055, 90)
            for i in range(4): K.emoji(c, "🍽", 130 + 130 * i, 1500 - 20 * (i % 2), 190, rot=14 * (i % 2))
            K.emoji(c, "🏃", lerp(300, 830, u), 1290 - 30 * abs(math.sin(t * 13)), 380 * (1 - .25 * u), alpha=1 - clamp((u - .85) / .15)) if u < 1 else None
        if n == 1:
            x = W / 2 + 330 * math.sin(t * 1.9); K.glow(c, W / 2, 1180, 600, GOLD, .5); K.emoji(c, "🪑", W / 2, 1400, 330, alpha=.9); K.emoji(c, "👵", x, 1140 - 18 * abs(math.sin(t * 9)), 420 * k, rot=5 * math.sin(t * 9)); K.emoji(c, "🍲", x + 150, 1290 - 18 * abs(math.sin(t * 9)), 230)
        if pop(c, W / 2, 850, (lt - .12) / .3):
            f = K.font(62, K.TF_XBOLD); w = min(960, K.text_w(quote, f) + 80); sc = min(1, 900 / K.text_w(quote, f)); rect(c, -w / 2, -66, w, 132, WHITE, 40); draw_text(c, quote, 0, 22, 62 * sc, INK, shadow=False); c.restore()
        placecard(c, W / 2, 1690, .92, n, lab, (lt - .25) / .3, col); return
    vgrad(c, 0xFF8A1020, 0xFF2A0410); table(c, t, 1640)
    for i, n in enumerate((5, 4, 3, 2, 1)): K.emoji(c, FACE[n], 125 + i * 207, 880 + 18 * abs(math.sin(t * 5 + i)), 190); c.drawCircle(125 + i * 207, 1020, 40, fill(WH[n][4])); draw_text(c, str(n), 125 + i * 207, 1041, 58, INK, shadow=False)


V5802 = dict(slug="5802_los_cinco_de_nochebuena", accent=GOLD, drone=0.0, scene=s_cena, mood="luz", music=0.06, voices=K.VOICES, send="AL GRUPO DE LA FAMILIA", rehook=None,
             sfx=[(f"p{n}", .12, "bubble", .3) for n in (5, 4, 3, 2, 1)] + [("s1b", .7, "bell", .16)], segs=[
    dict(id="h", who="nar", say="En Nochebuena vas a cenar con estas cinco personas. A ver si les pones nombre.", cap="Ponles *NOMBRE*", hold=.2),
    dict(id="p5", who="nar", cut=True, say="La cinco dice que ya está aparcando, y aún está en la ducha.", cap="La número *5*", hold=.3),
    dict(id="p4", who="nar", cut=True, say="La cuatro te pregunta, delante de todos, que para cuándo la boda.", cap="La número *4*", hold=.3),
    dict(id="p3", who="nar", cut=True, say="La tres no tiene hambre, y lleva ocho langostinos.", cap="La número *3*", hold=.3),
    dict(id="p2", who="nar", cut=True, say="La dos se va al baño, justo cuando toca recoger la mesa.", cap="La número *2*", hold=.3),
    dict(id="p1", who="nar", cut=True, say="Y la número uno ha cocinado para todos, y todavía no se ha sentado.", cap="Y la número *1*…", hold=.5),
    dict(id="s1b", who="nar", cut=True, say="Este año, que se siente contigo a cenar.", cap="Que *SE SIENTE* contigo", hold=.7),
    dict(id="cta", who="nar", cut=True, say="Mándalo al grupo de la familia, y poned nombre a cada número. ¿Tú cuál eres?", cap="¿*QUÉ NÚMERO* | eres tú?"),
])

# ============================ 5803 TU CUMPLEAÑOS EN LA CALCULADORA
assert all(((x.day * 20 + 3) * 5 + x.month) - 15 == x.day * 100 + x.month for x in (datetime.date(2024, 1, 1) + datetime.timedelta(i) for i in range(366)))
EX = [7 * 20, 7 * 20 + 3, (7 * 20 + 3) * 5, (7 * 20 + 3) * 5 + 5, (7 * 20 + 3) * 5 + 5 - 15]; assert EX == [140, 143, 715, 720, 705]
KEYS = ["7", "8", "9", "÷", "4", "5", "6", "×", "1", "2", "3", "−", "0", "C", "=", "+"]
STEP = {"s1": ("7×20=", 140, "TU DÍA × 20"), "s2": ("+3=", 143, "+ 3"), "s3": ("×5=", 715, "× 5"), "s4": ("+5=", 720, "+ TU MES"), "s5": ("−15=", 705, "− 15")}


def calc(c, x, y, s, t, disp, hot=None, hk=0.0, glow=0.0):
    """v61: calculadora; `hot` = tecla pulsada, hk 0–1 = cuánto brilla."""
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow: K.glow(c, 0, -260, 560, GOLD, glow)
    rect(c, -360, -470, 720, 940, 0xFF10131F, 70); c.drawRRect(RR(-360, -470, 720, 940, 70), stroke(0xFF4A5378, 8)); rect(c, -316, -426, 632, 190, 0xFFCFE8C8, 30)
    f = K.font(140, K.TF_XBOLD); ww = K.text_w(disp, f); sc = min(1, 570 / max(1, ww)); ff = K.font(140 * sc, K.TF_XBOLD); c.drawString(disp, 290 - ww * sc, -280, ff, fill(0xFF14301C))
    for i, k in enumerate(KEYS):
        xx = -237 + (i % 4) * 158; yy = -145 + (i // 4) * 158; on = hk if k == hot else 0; base = 0xFFFF9A2E if i % 4 == 3 or k == "=" else 0xFF2B3250
        rect(c, xx - 68, yy - 60 + 8, 136, 128, 0x88000000, 30); rect(c, xx - 68, yy - 60 + 8 * on, 136, 124, mix(base, WHITE, .75 * on), 30); draw_text(c, k, xx, yy + 30 + 8 * on, 84, INK if on > .4 else WHITE, shadow=False)
    c.restore()


def s_cumple(c, t, P, V):
    sid, lt, d = seg(P, t); sp = spoken(P, t); vgrad(c, 0xFF24207A, 0xFF07061E); vortex(c, t, CYAN)
    if sid == "h":
        q = random.Random(int(t * 14)); calc(c, W / 2, 1270, 1.05, t, f"{q.randint(1, 31)}/{q.randint(1, 12):02d}", q.choice(KEYS[:12]), 1.0, .5)
        for i, e in enumerate("🎂🎈🎁🎉"): K.emoji(c, e, (90, 990, 90, 990)[i], (900, 1010, 1560, 1650)[i] + 24 * math.sin(t * 3 + i), 170, rot=12 * math.sin(t * 4 + i))
        return
    if sid in STEP:
        seq, res, big = STEP[sid]; prevv = {"s1": "0", "s2": "140", "s3": "143", "s4": "715", "s5": "720"}[sid]
        if pop(c, W / 2, 840, .35 + lt / .3): s = 1 + .03 * math.sin(t * 7); c.scale(s, s); rect(c, -460, -115, 920, 210, GOLD, 50); draw_text(c, big, 0, 42, 140, INK, shadow=False); c.restore()
        t0 = .5; per = .34; j = int((lt - t0) / per) if lt >= t0 else -1; hk = 0; hot = None; disp = prevv
        if j >= 0:
            jj = min(j, len(seq) - 1); hot = seq[jj]; hk = clamp(1 - (lt - t0 - jj * per) / .28); body = seq[:jj + 1]; disp = str(res) if body.endswith("=") else ((prevv if sid != "s1" else "") + body)
        calc(c, W / 2, 1370, .82, t, disp, hot, hk)
        draw_text(c, "EJEMPLO: 7 DE MAYO", W / 2, 1822, 46, WHITE, outline=8)
        left = clamp((d - lt) / max(.1, d - sp)) if lt > sp else 1; rect(c, 190, 1850, 700, 26, 0x44FFFFFF, 13); rect(c, 190, 1850, 700 * left, 26, CYAN if left > .3 else RED, 13); return
    if sid == "s6":
        rays(c, t, 1180, GOLD, .22); K.glow(c, W / 2, 1180, 620, GOLD, .7); sp1 = ease_io(clamp((lt - .5) / .4)); kk = K.ease_back(clamp(lt / .3 + .2), 1.6)
        for txt, x, lab, col in (("7", W / 2 - 60 - 200 * sp1, "DÍA", GOLD), ("05", W / 2 + 110 + 130 * sp1, "MES", CYAN)):
            c.save(); c.translate(x, 1130); c.scale(kk, kk); w = 170 + 110 * len(txt); 
            if sp1 > .1: rect(c, -w / 2, -210, w, 400, with_alpha(0xFF0B1030, .95 * sp1), 50); c.drawRRect(RR(-w / 2, -210, w, 400, 50), stroke(with_alpha(col, sp1), 10)); draw_text(c, lab, 0, 150, 70, with_alpha(col, sp1), shadow=False)
            draw_text(c, txt, 0, 60, 250, WHITE, shadow=False); c.restore()
        confetti(c, lt - .4, 5, 70, 1200); bar(c, "EL EJEMPLO: 7 DE MAYO", 1500, 70, WHITE, INK, clamp((lt - .9) / .3)); K.emoji(c, "🎂", W / 2, 1720 - 20 * abs(math.sin(t * 5)), 260); return
    for i, e in enumerate("🎂🔮🎂"): K.emoji(c, e, 220 + i * 320, 880 + 28 * abs(math.sin(t * 5 + i)), 220, rot=10 * math.sin(t * 4 + i))


V5803 = dict(slug="5803_cumple_en_la_calculadora", accent=GOLD, drone=0.02, scene=s_cumple, mood="misterio", music=0.05, voices=K.VOICES, send="Y PÍDELE SOLO EL NÚMERO", rehook=None,
             sfx=[(s, .5 + .34 * i, "click", .28) for s, v in STEP.items() for i in range(len(v[0]))] + [("s6", .4, "bell", .18)], segs=[
    dict(id="h", who="nar", say="Abre la calculadora, y te digo qué día es tu cumpleaños.", cap="Sé *TU CUMPLEAÑOS*", hold=.6),
    dict(id="s1", who="nar", cut=True, say="Pon el día en que naciste, y multiplícalo por veinte.", cap="Tu *DÍA* por 20", hold=1.8),
    dict(id="s2", who="nar", cut=True, say="Al resultado le sumas tres, y pulsas igual.", cap="Súmale *3*", hold=1.2),
    dict(id="s3", who="nar", cut=True, say="Ahora multiplica por cinco, y pulsa igual otra vez.", cap="Multiplica por *5*", hold=1.2),
    dict(id="s4", who="nar", cut=True, say="Súmale el número de tu mes. Por ejemplo, mayo es el cinco.", cap="Suma *TU MES*", hold=1.4),
    dict(id="s5", who="nar", cut=True, say="Y para terminar, le restas quince al resultado.", cap="Resta *15*", hold=1.3),
    dict(id="s6", who="nar", cut=True, say="Mira la pantalla: primero está tu día, y después tu mes.", cap="¡Es *TU CUMPLE*!", hold=.8),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a alguien, y que te diga solo su número. Sabrás cuándo felicitarle.", cap="¿Te ha *SALIDO*? | *SÍ* o *NO*"),
])

# ============================ 5804 ¿QUIÉN DE LOS DOS?
QS = {"q1": ("⏰", "¿QUIÉN LLEGA TARDE?", (0xFF1C4F9C, 0xFF061536), CYAN), "q2": ("😴", "¿QUIÉN RONCA?", (0xFF5A2A9C, 0xFF160830), PURP),
      "q3": ("🔑", "¿QUIÉN PIERDE TODO?", (0xFFA8481A, 0xFF2E0F04), 0xFFFF9A4A), "q4": ("📱", "¿QUIÉN TE DEJA EN VISTO?", (0xFF1E6B4A, 0xFF06241A), GREEN),
      "q5": ("❤", "¿QUIÉN QUIERE MÁS?", (0xFF8A1040, 0xFF260414), PINK)}
TH = 1.5  # segundos de 3-2-1


def pointer(c, x, y, ang, s, col):
    """v61: flecha-mano gorda que señala a un lado."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); p = skia.Path(); p.moveTo(-60, 150); p.lineTo(-60, -60); p.lineTo(-130, -60); p.lineTo(0, -230); p.lineTo(130, -60); p.lineTo(60, -60); p.lineTo(60, 150); p.close()
    c.drawPath(p, stroke(0x88000000, 34)); c.drawPath(p, fill(col)); c.drawPath(p, stroke(WHITE, 12)); c.restore()


def duo(c, t, y, s=1.0, jump=0.0):
    for i, (e, x, col) in enumerate((("👩", 235, PINK), ("👨", 845, CYAN))):
        K.glow(c, x, y, 300 * s, col, .4); c.drawCircle(x, y, 190 * s, fill(0xFF101430)); c.drawCircle(x, y, 190 * s, stroke(col, 12)); K.emoji(c, e, x, y - 6 - jump * 40 * abs(math.sin(t * 9 + i)), 260 * s, rot=6 * math.sin(t * 4 + i * 2))


def s_duo(c, t, P, V):
    sid, lt, d = seg(P, t); sp = spoken(P, t)
    if sid == "h":
        vgrad(c, 0xFFB3121F, 0xFF2A0410); p = skia.Path(); p.moveTo(W / 2 + 60, 0); p.lineTo(W, 0); p.lineTo(W, H); p.lineTo(W / 2 - 60, H); p.close(); c.drawPath(p, fill(0xFF1C4F9C)); c.drawLine(W / 2 + 60, 0, W / 2 - 60, H, stroke(WHITE, 12))
        duo(c, t, 1080, 1.1, 1); pointer(c, W / 2, 1480, 80 * math.sin(t * 5.5), 1.0, GOLD); return
    if sid in QS:
        em, q, bg, col = QS[sid]; vgrad(c, *bg); go = sp + TH; u = lt - sp
        K.emoji(c, em, W / 2, 860 + 12 * math.sin(t * 5), 260 * K.ease_back(clamp(.4 + lt / .3), 1.6), rot=9 * math.sin(t * 6)); duo(c, t, 1290, .95, 1 if u > TH else .2)
        bar(c, q, 1068, 64, WHITE, INK, clamp(.4 + lt / .3))
        if u < 0: pointer(c, W / 2, 1590, 75 * math.sin(t * 5.5), .82, GOLD)
        elif u < TH:
            n = 3 - int(u / (TH / 3)); fr = (u % (TH / 3)) / (TH / 3); ring(c, W / 2, 1590, 150 + 16 * (1 - fr), 1 - u / TH, (GREEN, GOLD, RED)[3 - n]); draw_text(c, str(n), W / 2, 1650, 170, WHITE, shadow=False)
        else:
            s = K.ease_back(clamp((u - TH) / .2), 2.2); rays(c, t, 1590, col, .16); c.save(); c.translate(W / 2, 1600); c.scale(s, s); c.rotate(-4); rect(c, -400, -110, 800, 220, RED, 54); draw_text(c, "¡SEÑALAD!", 0, 46, 128, WHITE, shadow=False); c.restore()
        for i in range(5): c.drawCircle(W / 2 - 160 + i * 80, 1810, 20, fill(GOLD if i <= int(sid[1]) - 1 else 0x44FFFFFF))
        return
    if sid == "s6":
        vgrad(c, 0xFF8A1040, 0xFF260414); K.glow(c, W / 2, 1180, 700, PINK, .7); k = ease_io(clamp(lt / .9)); rays(c, t, 1180, GOLD, .16)
        for i, (e, sx) in enumerate((("👩", -1), ("👨", 1))): K.emoji(c, e, W / 2 + sx * lerp(340, 145, k), 1180 + 8 * math.sin(t * 4 + i), 360, rot=-sx * 9 * k)
        K.emoji(c, "❤", W / 2, 920 - 10 * math.sin(t * 7), 230 * K.ease_back(clamp((lt - .7) / .3), 1.9))
        for i in range(10): q = (t * .5 + i / 10) % 1; K.emoji(c, "❤", 100 + (i * 271) % 880, 1800 - 1000 * q, 76, alpha=.8 * math.sin(math.pi * q))
        bar(c, "OS HABÉIS ELEGIDO BIEN", 1620, 68, GOLD, INK, clamp((lt - d * .5) / .3)); return
    vgrad(c, 0xFFB3121F, 0xFF2A0410); duo(c, t, 900, .85, 1); K.emoji(c, "🍫", W / 2, 900 + 12 * math.sin(t * 5), 190, rot=10 * math.sin(t * 4))


V5804 = dict(slug="5804_quien_de_los_dos", accent=GOLD, drone=0.0, scene=s_duo, mood="luz", music=0.06, voices=K.VOICES, send="A ESA PERSONA, YA", rehook=None,
             sfx=[(q, f"e{i * TH / 3:.2f}", "tick", .3) for q in QS for i in range(3)] + [(q, f"e{TH}", "bubble", .45) for q in QS] + [("s6", .7, "bell", .16)], segs=[
    dict(id="h", who="nar", say="Ponte al lado de alguien, y señalad los dos a la vez.", cap="¿*QUIÉN* de los dos?", hold=.3),
    dict(id="q1", who="nar", cut=True, say="¿Quién llega siempre tarde?", cap="Pregunta *1*", hold=TH + .75),
    dict(id="q2", who="nar", cut=True, say="¿Quién ronca por las noches, y luego lo niega?", cap="Pregunta *2*", hold=TH + .75),
    dict(id="q3", who="nar", cut=True, say="¿Quién pierde siempre las llaves?", cap="Pregunta *3*", hold=TH + .75),
    dict(id="q4", who="nar", cut=True, say="¿Quién lee tus mensajes, y tarda un día en contestar?", cap="Pregunta *4*", hold=TH + .75),
    dict(id="q5", who="nar", cut=True, say="Y la última: ¿quién quiere más al otro?", cap="La *ÚLTIMA*", hold=TH + .85),
    dict(id="s6", who="nar", cut=True, say="Si en esta os habéis señalado cada uno a sí mismo, no os soltéis nunca.", cap="No os *SOLTÉIS*", hold=.4),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a esa persona. Quien más veces haya salido, paga el chocolate.", cap="¿A quién le toca | *PAGAR*?"),
])
no = lambda c, t, P: None
VIDEOS = {"5801": V5801, "5802": V5802, "5803": V5803, "5804": V5804}
def make_scene(k, V):
    def scene(c, t, P):
        V["scene"](c, t, P, V)
        if k == "5801":
            sid, lt, d = seg(P, t)
            if sid == "cta" and lt > .6: K.tag(c, W / 2, 1850, "MARTES 22/12 · 9:00 · TEATRO REAL", lt - .6, accent=WHITE, size=32)
    return scene


if __name__ == "__main__":
    arg = sys.argv[1]
    if arg == "check":
        sys.path.insert(0, '/home/claude/tts2'); import check_voice
        for k, V in VIDEOS.items():
            if len(sys.argv) > 2 and k not in sys.argv[2].split(","): continue
            vo = V["voices"]["nar"]; print(k, check_voice.check(V["segs"], speed=vo[1], voice=vo[0]), flush=True)
        print("FALLBACK", getattr(K.voice, "FALLBACK_USED", None)); raise SystemExit
    if arg == "dur":
        for k, V in VIDEOS.items():
            P = K.plan(V); print(k, round(P["total"], 1), {kk: round(v[0], 1) for kk, v in P["tl"].items()}); K.hook_lint(V)
        raise SystemExit
    pv = None
    if len(sys.argv) > 2: pv = "auto" if sys.argv[2] == "p" else [float(x) for x in sys.argv[2].split(",")]
    for k in (list(VIDEOS) if arg == "all" else arg.split(",")):
        V = VIDEOS[k]; K.run(V, make_scene(k, V), OUT, preview=pv)
