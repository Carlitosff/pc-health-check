"""Producción 22/12/2026 — RETO 10.000, día 23 (martes). Todo 2D salvo la ciudad. Voz: core.VOICES (supertonicR:5, ganadora del A/B del 04/12); Hugging Face sigue con 403.
LECTURA 21/12 (más 24 h del 20/12): CALCULADORA DEL CUMPLEAÑOS ya va por 5.083 vistas / 3.500 de alcance · 27 envíos (7,7/1k) · 20 guardados. La de la EDAD (21/12): 1.900 de
  alcance, 16 guardados pero 1 envío: adivinar la edad no da motivo para mandárselo a nadie; el cumpleaños sí ('sabrás cuándo felicitarle'). Tarjetas 1–31: 1.449 y 1 envío.
  POV la mesa de los niños 1.120 · 3 envíos · 73,8 % view rate (el mejor explorar de la semana). Ciudad 'tren lleno' (celebración) 147 de alcance.
MEZCLA: EXPLOTAR = (a) fecha cercana + persona lejana + encargo exacto (la cita 9,3/1k, superluna 24,7/1k) y (b) calculadora con respuesta propia que te dice algo DE OTRA
  persona (cumpleaños 7,7/1k). EXPLORAR = guion de preguntas para la abuela (encargo emocional nuevo) e inocentadas del 28/12 (top 3 útil, para guardar).
MEJORA DEL DÍA (motor v63): `world_clock()` (reloj de pared con ciudad y hora), `videocall()` (videollamada partida en dos), `googly()` (ojos de juguete que bailan),
  `frozen_bowl()` (bol de cereales congelado con escarcha y cuchara clavada), `rec_badge()` (punto REC + onda de voz), `cal_sheet()` (hoja de calendario dibujada a mano:
  el emoji 📅 enseña '17 de julio') y `STEPS` genérico en la calculadora.
  6001 EXPLOTAR · LAS UVAS DOS VECES: Canarias, Portugal, Reino Unido e Irlanda van con UTC+0 en invierno (península UTC+1): las 00:00 de allí son la 01:00 de aquí.
  6002 EXPLORAR · 3 PREGUNTAS PARA TU ABUELA (la tercera, grábala).
  6003 EXPLOTAR · CALCULADORA DEL ANIVERSARIO: ((m·4+13)·25 − 325) + d = 100m + d (assert con las 366 fechas).
  6004 EXPLORAR · 3 INOCENTADAS PARA EL 28 (lunes 28/12/2026), la nº 1 al final."""
import math, sys, random, datetime
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K
from core import W, H, WHITE, INK, clamp, lerp, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, vgrad, stars, snow
from dia_20261217 import pop
from dia_20261218 import mix, bar, vortex
from dia_20261220 import rays, confetti, calc, KEYS
OUT = "/home/claude/tiktok/outdaily"; SR = K.SR
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB18CFF; PINK = 0xFFFF7AB8; GRAPE = 0xFF7BD148
RR = lambda x, y, w, h, r: skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
def spoken(P, t): s = K.seg_at(P, t); return s["speech"][1] - s["a"]
assert datetime.date(2026, 12, 28).weekday() == 0 and datetime.date(2026, 12, 31).weekday() == 3


# ============================ utilidades v63
def world_clock(c, x, y, r, t, h, m, city, col, tick=True):
    """v63: reloj de pared con la ciudad debajo; las agujas avanzan despacio desde h:m."""
    K.glow(c, x, y, r * 1.5, col, .35); c.drawCircle(x, y, r + 16, fill(0xFF0B0F24)); c.drawCircle(x, y, r + 16, stroke(col, 12)); c.drawCircle(x, y, r, fill(0xFFF8F2E6))
    for i in range(12):
        a = i * math.pi / 6; c.drawLine(x + (r - 34) * math.sin(a), y - (r - 34) * math.cos(a), x + (r - 10) * math.sin(a), y - (r - 10) * math.cos(a), stroke(INK, 10 if i % 3 == 0 else 5))
    mm = m + (t * 2.0 if tick else 0); hh = h % 12 + mm / 60
    for ang, L, wd, cc in ((hh * math.pi / 6, r * .52, 16, INK), (mm * math.pi / 30, r * .78, 10, INK), (t * 2 * math.pi, r * .82, 4, RED)):
        c.drawLine(x, y, x + L * math.sin(ang), y - L * math.cos(ang), stroke(cc, wd))
    c.drawCircle(x, y, 14, fill(RED))
    f = K.font(54, K.TF_XBOLD); w = K.text_w(city, f) + 70; rect(c, x - w / 2, y + r + 40, w, 92, col, 30); draw_text(c, city, x, y + r + 106, 54, INK, shadow=False)


def grape_bunch(c, x, y, s, t, n=12, eaten=0):
    """12 uvas en racimo; las `eaten` primeras desaparecen con un pop."""
    pos = [(0, 0), (-1, 0), (1, 0), (-.5, .85), (.5, .85), (-1.5, .85), (1.5, .85), (-1, 1.7), (0, 1.7), (1, 1.7), (-.5, 2.55), (.5, 2.55)]
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(4 * math.sin(t * 2.5)); c.drawLine(0, -90, 10, -40, stroke(0xFF6B4A22, 14))
    for i, (px, py) in enumerate(pos[:n]):
        if i < eaten: continue
        cx, cy = px * 62, py * 58; c.drawCircle(cx, cy, 36, fill(GRAPE)); c.drawCircle(cx - 11, cy - 12, 10, fill(with_alpha(WHITE, .55)))
    c.restore()


def videocall(c, x, y, w, h, t, a, b, lab_a, lab_b, k=1.0):
    """v63: móvil con videollamada partida (arriba `a`, abajo `b`), cada mitad con su etiqueta."""
    if not pop(c, x, y, k): return
    rect(c, -w / 2 - 22, -h / 2 - 22, w + 44, h + 44, 0xFF05070D, 70); half = h / 2
    for i, (e, lab, col) in enumerate(((a, lab_a, 0xFF2463D8), (b, lab_b, 0xFFD6457A))):
        yy = -h / 2 + i * half; rect(c, -w / 2, yy, w, half - 6, mix(col, 0xFF000000, .35), 46)
        K.emoji(c, e, 0, yy + half * .48 + 8 * math.sin(t * 4 + i), half * .62, rot=4 * math.sin(t * 3 + i)); K.emoji(c, "🍇", w * .3, yy + half * .66, half * .25, rot=10 * math.sin(t * 5 + i))
        f = K.font(40, K.TF_XBOLD); ww = K.text_w(lab, f) + 46; rect(c, -w / 2 + 24, yy + 22, ww, 66, 0xCC000000, 24); draw_text(c, lab, -w / 2 + 24 + ww / 2, yy + 68, 40, WHITE, shadow=False)
    c.restore()


def cal_sheet(c, x, y, s, day, month, t=0.0, col=RED, k=1.0):
    """v63: hoja de calendario dibujada a mano (el emoji 📅 pone '17 de julio')."""
    if not pop(c, x, y, k): return
    c.scale(s, s); c.rotate(3 * math.sin(t * 2)); rect(c, -170, -190, 340, 400, 0x55000000, 36); rect(c, -180, -200, 360, 400, WHITE, 36); rect(c, -180, -200, 360, 110, col, 36); rect(c, -180, -130, 360, 40, col)
    draw_text(c, month, 0, -122, 60, WHITE, shadow=False); draw_text(c, str(day), 0, 120, 210, INK, shadow=False)
    for xx in (-100, 100): c.drawCircle(xx, -200, 18, fill(0xFF333A55))
    c.restore()


def googly(c, x, y, r, t, seed=0):
    """v63: ojo de juguete con la pupila suelta que baila."""
    q = random.Random(seed); ph = q.uniform(0, 6)
    c.drawCircle(x, y, r, fill(WHITE)); c.drawCircle(x, y, r, stroke(INK, max(3, r * .1)))
    a = t * q.uniform(5, 9) + ph; d = r * .42; c.drawCircle(x + d * math.cos(a), y + d * abs(math.sin(a * 1.3)) + r * .05, r * .5, fill(INK))


def frozen_bowl(c, x, y, s, t, frost=1.0, lift=0.0):
    """v63: bol de cereales con leche congelada, escarcha y cuchara clavada. `lift` levanta bol+cuchara juntos."""
    c.save(); c.translate(x, y - 260 * lift); c.scale(s, s)
    c.save(); c.rotate(-18 + 4 * math.sin(t * 20) * lift); rect(c, -24, -430, 48, 330, 0xFFC9D2DE, 20); c.drawOval(skia.Rect.MakeXYWH(-60, -470, 120, 150), fill(0xFFC9D2DE)); c.restore()
    c.drawOval(skia.Rect.MakeXYWH(-300, -110, 600, 120), fill(mix(0xFFF4F1E8, 0xFFCFE9FF, frost)))
    q = random.Random(4)
    for i in range(16):
        cx, cy = q.uniform(-240, 240), q.uniform(-90, -20); c.drawCircle(cx, cy, q.uniform(18, 28), fill(mix(0xFFE0A040, 0xFFE8D8C0, frost * .5)))
    p = skia.Path(); p.moveTo(-310, -50); p.cubicTo(-290, 230, 290, 230, 310, -50); p.close(); c.drawPath(p, fill(0xFF2463D8)); c.drawPath(p, stroke(0xFF173E8C, 8))
    if frost > 0:
        for i in range(22):
            fx, fy = q.uniform(-300, 300), q.uniform(-120, 120); a = frost * (.5 + .5 * math.sin(t * 3 + i))
            for an in (0, 60, 120): c.drawLine(fx - 14 * math.cos(math.radians(an)), fy - 14 * math.sin(math.radians(an)), fx + 14 * math.cos(math.radians(an)), fy + 14 * math.sin(math.radians(an)), stroke(with_alpha(WHITE, a), 3))
    c.restore()


def rec_badge(c, x, y, t, k=1.0):
    """v63: píldora REC parpadeante con onda de voz."""
    if not pop(c, x, y, k): return
    rect(c, -300, -70, 600, 140, 0xEE101018, 70); on = (t * 1.6) % 1 < .6; c.drawCircle(-220, 0, 30, fill(RED if on else 0xFF5A1018)); draw_text(c, "REC", -120, 22, 60, WHITE, shadow=False)
    for i in range(14):
        hgt = 14 + 40 * abs(math.sin(t * 7 + i * .9)); rect(c, 0 + i * 19, -hgt / 2, 10, hgt, GOLD, 5)
    c.restore()


# ============================ 6001 LAS UVAS DOS VECES
def s_uvas(c, t, P, V):
    sid, lt, d = seg(P, t)
    if sid == "h":
        vgrad(c, 0xFF1A1050, 0xFF05031A); stars(c, t, 90, 5, 1900); rays(c, t, 1180, GOLD, .10)
        world_clock(c, 290, 1080, 190, t, 0, 0, "PENÍNSULA", GOLD); world_clock(c, 790, 1080, 190, t, 23, 0, "CANARIAS", CYAN)
        grape_bunch(c, 290, 1500, .9, t, 12, int(t * 4) % 13); grape_bunch(c, 790, 1500, .9, t, 12, 0)
        draw_text(c, "×2", W / 2, 1560, 150, GOLD, outline=10); return
    if sid == "s1":
        vgrad(c, 0xFF0E2A6E, 0xFF040A22); stars(c, t, 60, 7, 1900, .7); k = ease_io(clamp(lt / .8))
        world_clock(c, 290, 1100, 190, t * .2, 0, 0, "00:00 AQUÍ", GOLD); world_clock(c, 790, 1100, 190, t * .2, 23, 0, "23:00 ALLÍ", CYAN)
        bar(c, "UNA HORA MENOS", 1620, 76, CYAN, INK, clamp((lt - .6) / .3)); return
    if sid == "s2":
        vgrad(c, 0xFF3A1A6E, 0xFF0C0620); K.glow(c, W / 2, 1180, 650, GOLD, .5)
        for i in range(12):
            q = (t * .6 + i / 12) % 1; K.emoji(c, "🍇", 120 + (i * 241) % 840, 1850 - 1100 * q, 80, alpha=.85 * math.sin(math.pi * q))
        videocall(c, W / 2, 1220, 620, 980, t, "👵", "🧑", "CANARIAS · 00:00", "TÚ · 01:00", clamp(lt / .35 + .2))
        return
    if sid == "s3":
        vgrad(c, 0xFF0E5A50, 0xFF04201E); rays(c, t, 1150, CYAN, .10)
        for i, (city, em) in enumerate((("CANARIAS", "🌋"), ("PORTUGAL", "🐟"), ("REINO UNIDO", "☂"), ("IRLANDA", "☘"))):
            k = clamp((lt - .15 - i * .35) / .3)
            if pop(c, W / 2, 900 + i * 210, k):
                rect(c, -400, -82, 800, 164, WHITE, 40); K.emoji(c, em, -310, 0, 100, rot=8 * math.sin(t * 4 + i)); draw_text(c, city, 30, 22, 66, INK, shadow=False); draw_text(c, "−1 h", 300, 22, 56, RED, shadow=False); c.restore()
        return
    vgrad(c, 0xFF1A1050, 0xFF05031A); stars(c, t, 80, 9, 1900); K.glow(c, W / 2, 860, 420, GOLD, .4)
    grape_bunch(c, 300, 800, .8, t); grape_bunch(c, 780, 800, .8, t + 1)
    if pop(c, W / 2, 1010, clamp((lt - 1.0) / .35)): draw_text(c, "00:00  +  01:00", 0, 20, 70, GOLD, outline=8); c.restore()


V6001 = dict(slug="6001_uvas_dos_veces", accent=GOLD, drone=0.02, scene=s_uvas, mood="luz", music=0.06, voices=K.VOICES, send="A QUIEN TIENES LEJOS", rehook=None,
             sfx=[("s1", .5, "bell", .14), ("s2", .2, "bubble", .3), ("cta", .3, "bubble", .3)] + [("s3", .15 + .35 * i, "click", .25) for i in range(4)], segs=[
    dict(id="h", who="nar", say="En Nochevieja puedes tomarte las uvas dos veces, con quien tienes lejos.", cap="Las uvas *DOS VECES*", hold=.3),
    dict(id="s1", who="nar", cut=True, say="En Canarias van una hora por detrás: cuando aquí suenan las doce, allí son las once.", cap="Canarias: *UNA HORA* menos", hold=.4),
    dict(id="s2", who="nar", cut=True, say="Así que a la una de la mañana le haces una videollamada, y os tomáis juntos las segundas uvas.", cap="A la *1*: las *SEGUNDAS*", hold=.5),
    dict(id="s3", who="nar", cut=True, say="Y vale igual si vive en Portugal, en Londres o en Irlanda, que también van una hora por detrás.", cap="Portugal, Londres, *IRLANDA*", hold=.5),
    dict(id="cta", who="nar", cut=True, say="Mándaselo, y escríbele solo esto: a la una, nuestras uvas. Y sígueme, que mañana te digo a qué hora sale la superluna.", cap="Escríbele: | *«A LA 1, NUESTRAS UVAS»*"),
])

# ============================ 6002 TRES PREGUNTAS PARA TU ABUELA
def sepia_room(c, t, warm=1.0):
    vgrad(c, mix(0xFF2A1A0C, 0xFF5A3A1C, warm), 0xFF120A04)
    for i in range(3):
        x = 220 + i * 320; fl = 1 + .08 * math.sin(t * 13 + i * 2); K.glow(c, x, 760, 160 * fl, 0xFFFFB04A, .5); K.emoji(c, "🕯", x, 820, 120)


def s_abuela(c, t, P, V):
    sid, lt, d = seg(P, t)
    if sid == "h":
        sepia_room(c, t); K.glow(c, W / 2, 1220, 560, GOLD, .55); K.emoji(c, "👵", W / 2, 1240 + 10 * math.sin(t * 3), 520, rot=3 * math.sin(t * 2))
        for i in range(3):
            a = -2.4 + i * .8 + .1 * math.sin(t * 3 + i); x = W / 2 + 390 * math.cos(a) + 10; y = 1180 + 360 * math.sin(a)
            if pop(c, x, y, clamp(t / .2 - i * .5 + .6)): c.drawCircle(0, 0, 84, fill(WHITE)); draw_text(c, str(i + 1), 0, 30, 92, INK, shadow=False); c.drawCircle(0, 0, 84, stroke(GOLD, 8)); c.restore()
        return
    if sid in ("q1", "q2", "q3"):
        n = int(sid[1]); sepia_room(c, t, .6 + .2 * n)
        if n == 1:
            K.emoji(c, "📺", 300, 1270, 300, rot=-4); K.emoji(c, "👧", 700, 1270 + 14 * abs(math.sin(t * 6)), 340); snow(c, t, 70, 3, .6)
        if n == 2:
            u = clamp((lt - .5) / .8); K.emoji(c, "🎁", W / 2, 1330 - 60 * u, 440 * (1 - .2 * u), rot=6 * math.sin(t * 9) * (1 - u)); confetti(c, max(0, lt - 1.1), 7, 50, 1250)
            K.emoji(c, "🧸", W / 2, 1150, 300 * K.ease_back(clamp((lt - 1.2) / .3), 1.7)) if lt > 1.2 else None
        if n == 3:
            K.emoji(c, "🍲", 330, 1290 + 6 * math.sin(t * 4), 330); K.emoji(c, "📱", 760, 1250, 380, rot=-8 + 2 * math.sin(t * 3)); rec_badge(c, W / 2, 1620, t, clamp((lt - .5) / .3))
            for i in range(4): q = (t * .5 + i / 4) % 1; K.emoji(c, "💨", 330 + 30 * math.sin(i + t), 1100 - 200 * q, 80, alpha=1 - q)
        qs = {1: "¿CÓMO ERA TU NOCHEBUENA?", 2: "¿TU MEJOR REGALO?", 3: "¿QUÉ RECETA ME ENSEÑAS?"}
        if pop(c, W / 2, 930, clamp(lt / .3 + .3)):
            f = K.font(60, K.TF_XBOLD); w = min(980, K.text_w(qs[n], f) + 220); sc = min(1, 760 / K.text_w(qs[n], f)); rect(c, -w / 2, -78, w, 156, 0xFFFFF6E0, 40)
            c.drawCircle(-w / 2 + 80, 0, 56, fill(GOLD)); draw_text(c, str(n), -w / 2 + 80, 30, 84, INK, shadow=False); draw_text(c, qs[n], 60, 22, 60 * sc, INK, shadow=False); c.restore()
        return
    if sid == "s4":
        sepia_room(c, t, 1.2); K.glow(c, W / 2, 1180, 650, PINK, .5); K.emoji(c, "❤", W / 2, 1180, 380 + 20 * math.sin(t * 6))
        for i in range(30):
            hgt = 30 + 140 * abs(math.sin(t * 6 + i * .7)) * math.sin(math.pi * i / 29); rect(c, 120 + i * 28, 1560 - hgt / 2, 16, hgt, GOLD, 8)
        bar(c, "SU VOZ, GUARDADA", 1760, 66, WHITE, INK, clamp((lt - .5) / .3)); return
    sepia_room(c, t); K.emoji(c, "👵", W / 2, 900 + 8 * math.sin(t * 3), 260)
    for i, e in enumerate("🧑👩"): K.emoji(c, e, 300 + i * 480, 960 + 10 * math.sin(t * 4 + i), 200)


V6002 = dict(slug="6002_preguntas_abuela", accent=GOLD, drone=0.0, scene=s_abuela, mood="luz", music=0.07, voices=K.VOICES, send="A TU HERMANO O A TU PRIMA", rehook=None,
             sfx=[("q1", .1, "bubble", .3), ("q2", .1, "bubble", .3), ("q3", .1, "bubble", .3), ("q3", .5, "click", .3), ("s4", .4, "bell", .14)], segs=[
    dict(id="h", who="nar", say="Esta Nochebuena, hazle a tu abuela estas tres preguntas. La tercera, grábala.", cap="3 preguntas para *TU ABUELA*", hold=.3),
    dict(id="q1", who="nar", cut=True, say="Primera: ¿cómo era la Nochebuena cuando tú eras pequeña?", cap="¿Cómo era *TU NOCHEBUENA*?", hold=.6),
    dict(id="q2", who="nar", cut=True, say="Segunda: ¿cuál es el regalo que más ilusión te ha hecho en la vida?", cap="¿Tu *MEJOR REGALO*?", hold=.6),
    dict(id="q3", who="nar", cut=True, say="Y la tercera: ¿qué receta tuya quieres que aprenda yo? Esa respuesta, grábala en el móvil.", cap="¿Qué *RECETA* me enseñas?", hold=.6),
    dict(id="s4", who="nar", cut=True, say="Porque algún día vas a querer volver a escuchar su voz, contándote esa receta.", cap="Su *VOZ*, guardada", hold=.6),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a tu hermano o a tu prima, y este año se las hacéis juntos. ¿Cuál es la receta de tu abuela?", cap="¿Cuál es *LA RECETA* | de tu abuela?"),
])

# ============================ 6003 LA CALCULADORA DEL ANIVERSARIO
assert all(((x.month * 4 + 13) * 25 - 325) + x.day == x.month * 100 + x.day for x in (datetime.date(2024, 1, 1) + datetime.timedelta(i) for i in range(366)))
EX6 = [6 * 4, 6 * 4 + 13, (6 * 4 + 13) * 25, (6 * 4 + 13) * 25 - 325, (6 * 4 + 13) * 25 - 325 + 9]; assert EX6 == [24, 37, 925, 600, 609]
STEPS = {"s1": ("6×4=", 24, "TU MES × 4", "0"), "s2": ("+13=", 37, "+ 13", "24"), "s3": ("×25=", 925, "× 25", "37"), "s4": ("−325=", 600, "− 325", "925"), "s5": ("+9=", 609, "+ TU DÍA", "600")}


def s_aniv(c, t, P, V):
    sid, lt, d = seg(P, t); sp = spoken(P, t); vgrad(c, 0xFF7A1050, 0xFF1E0414); vortex(c, t, PINK)
    if sid == "h":
        q = random.Random(int(t * 14)); calc(c, W / 2, 1270, 1.05, t, f"{q.randint(1, 31)}/{q.randint(1, 12):02d}", q.choice(KEYS[:12]), 1.0, .5)
        for i, e in enumerate("💑❤💍❤"): K.emoji(c, e, (90, 990, 90, 990)[i], (900, 1010, 1560, 1650)[i] + 24 * math.sin(t * 3 + i), 170, rot=12 * math.sin(t * 4 + i))
        return
    if sid in STEPS:
        seq, res, big, prevv = STEPS[sid]
        if pop(c, W / 2, 840, .35 + lt / .3): s = 1 + .03 * math.sin(t * 7); c.scale(s, s); rect(c, -460, -115, 920, 210, PINK, 50); draw_text(c, big, 0, 42, 130, INK, shadow=False); c.restore()
        t0 = .5; per = .34; j = int((lt - t0) / per) if lt >= t0 else -1; hk = 0; hot = None; disp = prevv
        if j >= 0:
            jj = min(j, len(seq) - 1); hot = seq[jj]; hk = clamp(1 - (lt - t0 - jj * per) / .28); body = seq[:jj + 1]; disp = str(res) if body.endswith("=") else ((prevv if sid != "s1" else "") + body)
        calc(c, W / 2, 1370, .82, t, disp, hot, hk)
        draw_text(c, "EJEMPLO: 9 DE JUNIO", W / 2, 1822, 46, WHITE, outline=8)
        left = clamp((d - lt) / max(.1, d - sp)) if lt > sp else 1; rect(c, 190, 1850, 700, 26, 0x44FFFFFF, 13); rect(c, 190, 1850, 700 * left, 26, CYAN if left > .3 else RED, 13); return
    if sid == "s6":
        rays(c, t, 1180, GOLD, .22); K.glow(c, W / 2, 1180, 620, PINK, .7); sp1 = ease_io(clamp((lt - .5) / .4)); kk = K.ease_back(clamp(lt / .3 + .2), 1.6)
        for txt, x, lab, col in (("6", W / 2 - 60 - 200 * sp1, "MES", PINK), ("09", W / 2 + 110 + 130 * sp1, "DÍA", GOLD)):
            c.save(); c.translate(x, 1130); c.scale(kk, kk); w = 170 + 110 * len(txt)
            if sp1 > .1: rect(c, -w / 2, -210, w, 400, with_alpha(0xFF2A0820, .95 * sp1), 50); c.drawRRect(RR(-w / 2, -210, w, 400, 50), stroke(with_alpha(col, sp1), 10)); draw_text(c, lab, 0, 150, 70, with_alpha(col, sp1), shadow=False)
            draw_text(c, txt, 0, 60, 250, WHITE, shadow=False); c.restore()
        confetti(c, lt - .4, 5, 70, 1200); cal_sheet(c, W / 2, 1640, .7, 9, "JUNIO", t, PINK, clamp((lt - .9) / .3)); return
    for i, e in enumerate("💑🔮💑"): K.emoji(c, e, 220 + i * 320, 880 + 28 * abs(math.sin(t * 5 + i)), 220, rot=10 * math.sin(t * 4 + i))


V6003 = dict(slug="6003_aniversario_calculadora", accent=PINK, drone=0.02, scene=s_aniv, mood="misterio", music=0.05, voices=K.VOICES, send="A TU PAREJA: SOLO EL NÚMERO", rehook=None,
             sfx=[(s, .5 + .34 * i, "click", .28) for s, v in STEPS.items() for i in range(len(v[0]))] + [("s6", .4, "bell", .18)], segs=[
    dict(id="h", who="nar", say="Abre la calculadora, y te digo qué día empezasteis tu pareja y tú.", cap="Sé vuestro *ANIVERSARIO*", hold=.4),
    dict(id="s1", who="nar", cut=True, say="Pon el mes en que empezasteis, y multiplícalo por cuatro.", cap="Tu *MES* por 4", hold=1.2),
    dict(id="s2", who="nar", cut=True, say="Al resultado le sumas trece, y pulsas igual.", cap="Súmale *13*", hold=1.0),
    dict(id="s3", who="nar", cut=True, say="Ahora lo multiplicas todo por veinticinco.", cap="Multiplica por *25*", hold=1.0),
    dict(id="s4", who="nar", cut=True, say="Le restas trescientos veinticinco, y pulsas igual.", cap="Resta *325*", hold=1.1),
    dict(id="s5", who="nar", cut=True, say="Y al final, le sumas el día en que empezasteis.", cap="Suma *TU DÍA*", hold=1.0),
    dict(id="s6", who="nar", cut=True, say="Mira: primero está el mes, y al final, el día.", cap="¡Es *VUESTRO DÍA*!", hold=.7),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a tu pareja, y pídele solo el número. Si no le sale vuestro aniversario, tenéis que hablar.", cap="¿Le ha *SALIDO*? | *SÍ* o *NO*"),
])

# ============================ 6004 TRES INOCENTADAS PARA EL 28
def fridge(c, t, k=1.0):
    rect(c, 140, 700, 800, 1100, 0xFFE8EEF4, 40); rect(c, 170, 730, 740, 1040, 0xFFF8FCFF, 30); K.glow(c, W / 2, 900, 500, 0xFFFFF6D0, .5)
    for y in (1010, 1330): rect(c, 170, y, 740, 16, 0xFFBFD0E0)
    items = [("🥚", 290, 920), ("🧀", 540, 920), ("🍅", 790, 920), ("🥛", 300, 1230), ("🍰", 560, 1240), ("🥕", 800, 1240), ("🍋", 330, 1560), ("🍗", 600, 1560), ("🍇", 820, 1560)]
    for i, (e, x, y) in enumerate(items):
        K.emoji(c, e, x, y + 4 * math.sin(t * 5 + i), 170)
        if clamp(k * 9 - i) > 0: googly(c, x - 34, y - 26, 26 * clamp(k * 9 - i), t, i); googly(c, x + 34, y - 26, 26 * clamp(k * 9 - i), t, i + 20)


def cracked_phone(c, x, y, s, t, k=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); rect(c, -300, -560, 600, 1120, 0xFF05070D, 80); rect(c, -276, -536, 552, 1072, 0xFF2A4A9C, 60)
    q = random.Random(9); cx, cy = 60, -120
    for i in range(int(14 * k)):
        a = q.uniform(0, 6.3); L = q.uniform(200, 700); p = skia.Path(); p.moveTo(cx, cy); x1, y1 = cx, cy
        for j in range(4): x1 += L / 4 * math.cos(a + q.uniform(-.4, .4)); y1 += L / 4 * math.sin(a + q.uniform(-.4, .4)); p.lineTo(x1, y1)
        c.save(); c.clipRRect(RR(-276, -536, 552, 1072, 60), True); c.drawPath(p, stroke(with_alpha(WHITE, .85), 5)); c.restore()
    c.drawCircle(cx, cy, 30 * k, fill(with_alpha(WHITE, .7))); c.restore()


def s_inocente(c, t, P, V):
    sid, lt, d = seg(P, t)
    if sid == "h":
        vgrad(c, 0xFF0E6E5A, 0xFF03201A); rays(c, t, 1180, GOLD, .12); cal_sheet(c, W / 2, 1150, 1.25, 28, "DICIEMBRE", t, RED)
        for i, e in enumerate("😂🤡🙈😱"): K.emoji(c, e, (150, 930, 170, 910)[i], (820, 860, 1560, 1600)[i] + 26 * math.sin(t * 4 + i), 190, rot=14 * math.sin(t * 5 + i))
        return
    if sid == "p3":
        vgrad(c, 0xFF1C4F9C, 0xFF061536); fridge(c, t, clamp((lt - .3) / 1.2))
    elif sid == "p2":
        vgrad(c, 0xFF5A2A9C, 0xFF160830); u = clamp((lt - .6) / .4); cracked_phone(c, W / 2 - 90, 1280, .82, t, u); K.emoji(c, "😱", 850, 1500 + 8 * math.sin(t * 25) * u, 300 * u)
    elif sid in ("p1", "s4"):
        vgrad(c, 0xFF0E5A8A, 0xFF02182A); snow(c, t, 90, 4, .7)
        if sid == "p1":
            frozen_bowl(c, W / 2, 1400, 1.0, t, clamp((lt - .6) / 1.2))
            if lt > .8: K.emoji(c, "❄", 250, 1000 + 10 * math.sin(t * 3), 160); K.emoji(c, "❄", 830, 1060 + 10 * math.sin(t * 3 + 1), 130)
        else:
            lf = abs(math.sin(clamp((lt - .5) / 1.6) * math.pi)) * (1 if lt > .5 else 0); frozen_bowl(c, W / 2, 1450, 1.0, t, 1.0, lf); K.emoji(c, "✊", W / 2 + 60, 920 - 260 * lf, 200)
            K.emoji(c, "😤", 860, 1100 + 10 * math.sin(t * 20), 240); bar(c, "NO SE MUEVE", 1760, 70, GOLD, INK, clamp((lt - 1) / .3)); return
    else:
        vgrad(c, 0xFF0E6E5A, 0xFF03201A); cal_sheet(c, W / 2, 830, .62, 28, "DICIEMBRE", t, RED)
        for i, e in enumerate("🤫🤝"): K.emoji(c, e, 260 + i * 560, 840 + 12 * math.sin(t * 4 + i), 180)
        return
    n = int(sid[1]); labs = {3: "OJOS EN LA NEVERA", 2: "PANTALLA «ROTA»", 1: "CEREALES CONGELADOS"}
    if pop(c, W / 2, 600 if n == 3 else 760, clamp(lt / .3 + .3)):
        rect(c, -440, -80, 880, 160, WHITE, 40); c.drawCircle(-370, 0, 62, fill((GOLD, CYAN, RED)[3 - n] if n != 1 else GOLD)); draw_text(c, str(n), -370, 32, 90, INK, shadow=False)
        f = K.font(58, K.TF_XBOLD); sc = min(1, 680 / K.text_w(labs[n], f)); draw_text(c, labs[n], 50, 22, 58 * sc, INK, shadow=False); c.restore()


V6004 = dict(slug="6004_inocentadas_28", accent=GOLD, drone=0.0, scene=s_inocente, mood="luz", music=0.06, voices=K.VOICES, send="A TU CÓMPLICE (NO A LA VÍCTIMA)", rehook=None,
             sfx=[("p3", .1, "bubble", .3), ("p2", .6, "click", .4), ("p1", .1, "bubble", .3), ("s4", .6, "tick", .3), ("s4", 1.2, "tick", .3)], segs=[
    dict(id="h", who="nar", say="Tres inocentadas para el veintiocho, y la número uno no falla nunca.", cap="3 inocentadas para el *28*", hold=.3),
    dict(id="p3", who="nar", cut=True, say="La tres: ponle ojos de juguete a todo lo que hay en la nevera.", cap="La *3* · ojos en la nevera", hold=.6),
    dict(id="p2", who="nar", cut=True, say="La dos: cámbiale el fondo del móvil por una foto de una pantalla rota.", cap="La *2* · pantalla «rota»", hold=.6),
    dict(id="p1", who="nar", cut=True, say="Y la número uno: la noche antes, mete en el congelador un bol de cereales con leche, con la cuchara dentro.", cap="La *1* · cereales *CONGELADOS*", hold=.5),
    dict(id="s4", who="nar", cut=True, say="Por la mañana se lo pones en la mesa, y la cuchara no se mueve.", cap="La cuchara *NO SE MUEVE*", hold=.7),
    dict(id="cta", who="nar", cut=True, say="Guárdalo para el lunes, y mándaselo a tu cómplice. A la víctima, ni se te ocurra.", cap="Mándaselo a tu *CÓMPLICE*"),
])
VIDEOS = {"6001": V6001, "6002": V6002, "6003": V6003, "6004": V6004}


def make_scene(k, V):
    def scene(c, t, P):
        V["scene"](c, t, P, V)
        sid, lt, d = seg(P, t)
        if k == "6001" and sid == "s1" and lt > .6: K.tag(c, W / 2, 1850, "HORARIO DE INVIERNO: PENÍNSULA UTC+1 · CANARIAS UTC+0", lt - .6, accent=WHITE, size=28)
        if k == "6004" and sid == "cta" and lt > .4: K.tag(c, W / 2, 1850, "LUNES 28 DE DICIEMBRE · DÍA DE LOS SANTOS INOCENTES", lt - .4, accent=WHITE, size=30)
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
