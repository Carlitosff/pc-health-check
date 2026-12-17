"""Producción 17/12/2026 — RETO 10.000, día 18 (jueves). Todo 2D salvo la ciudad. Voz: core.VOICES (supertonicR:5); Hugging Face sigue con 403.
CRUCE DE FRANJAS (2.º día): las pruebas interactivas van a 13:00 y 19:30 y la noticia útil a 17:30.
MEJORA DEL DÍA (motor v58): `retro()` = sonidos de los 80–90 sintetizados (tele sin señal, teléfono de rueda, impresora matricial, módem) que se
  dibujan con su onda real; `phone_band()` = voz filtrada como por teléfono; `refran()` = quiz de refranes con emojis; RINK en la ciudad 3D.
  5501 EXPLORAR · EL CUMPLEAÑOS MENOS FRECUENTE: 25/12. Euronews ES 02/04/2026 (INE 1921–2020: 25/12 = el de menos alumbramientos) y Mujer y Madre Hoy
       (INE 2010–19: 25/12, 1/1 y 6/1; 410 nacimientos el 25/12/2020 de 339.206 en el año → media 927/día, cálculo propio).
  5502 EXPLORAR · REFRANES CON EMOJIS (dominio popular).
  5503 EXPLOTAR · NOTICIA ÚTIL CON PLAN: voz clonada y palabra clave familiar (¡HOLA! 17/11/2025: Policía Nacional e INCIBE, 'una frase absurda',
       'cuelgas y llamas tú al número real'; Telecinco 22/04/2026). No se da cifra de segundos: las fuentes discrepan (3 o 15).
  5504 EXPLOTAR · PRUEBA EN DIRECTO: ¿reconoces estos 4 sonidos? (continuación del pitido del 16/12)."""
import math, sys, random
import numpy as np, skia
from scipy.signal import butter, sosfilt
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, vgrad, stars, snow
from dia_20261208 import rebus, ring
from dia_20261216 import mum
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB18CFF; PINK = 0xFFFF7AB8
MEDIA20 = 339206 / 366
assert round(MEDIA20) == 927 and 410 / MEDIA20 < .5


def pop(c, x, y, k, f=1.7):
    """abre save() con entrada de muelle; devuelve False si aún no toca."""
    if k <= 0:
        return False
    s = K.ease_back(clamp(k), f); c.save(); c.translate(x, y); c.scale(s, s); return True


# ============================ 5501 EL CUMPLEAÑOS MENOS FRECUENTE
DIM = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; MN = "EFMAMJJASOND"


def year(c, t, off, hi=None, y0=740):
    """calendario anual: 12 filas × 31 días; `off` (0–1) = fracción de días apagados en orden aleatorio fijo; hi = [(mes, día, color)]."""
    q = random.Random(12); cw, ch = 30, 84
    for m in range(12):
        draw_text(c, MN[m], 48, y0 + m * ch + 52, 40, WHITE, shadow=False)
        for d in range(DIM[m]):
            r = q.random(); x = 84 + d * cw; y = y0 + m * ch
            h = next((e for e in (hi or []) if e[0] == m + 1 and e[1] == d + 1), None)
            gone = clamp((off * 1.15 - r) / .12) if h is None else 0
            col = h[2] if h else skia.ColorSetARGB(255, *[int(v) for v in ((90 + 60 * math.sin(m * .6 + d * .2 + t)), 110 + 40 * math.sin(d * .3 - t), 220)])
            if gone < 1:
                s = 1 - .5 * gone
                rect(c, x + (1 - s) * 13, y + (1 - s) * 32, 26 * s, 64 * s, with_alpha(col, 1 - .88 * gone), 7)
            else:
                rect(c, x + 6.5, y + 16, 13, 32, 0x1FFFFFFF, 5)
            if h:
                K.glow(c, x + 13, y + 32, 80 + 20 * math.sin(t * 7), col, .9); rect(c, x - 3, y - 4, 32, 72, col, 8)


def leaf(c, x, y, s, t, day, mon, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rect(c, -190, -210, 392, 432, 0x66000000, 34); rect(c, -196, -216, 392, 432, WHITE, 34)
    rect(c, -196, -216, 392, 120, RED, 34); rect(c, -196, -150, 392, 54, RED)
    draw_text(c, mon, 0, -130, 64, WHITE, shadow=False); draw_text(c, day, 0, 160, 270, INK, shadow=False); c.restore()


def s_cum(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF1B1250, 0xFF07061C)
    if sid == "h":
        year(c, t, 0); x = 540 + 380 * math.sin(t * 2.1); y = 1240 + 300 * math.sin(t * 1.5)
        K.emoji(c, "🔍", x + 60, y + 60, 330, rot=8 * math.sin(t * 3)); return
    if sid == "s1":
        k = ease_io(clamp(lt / (d * .85))); year(c, t, .97 * k, [(12, 25, GOLD)] if k > .93 else None)
        if pop(c, W / 2, 1200, (lt - .2) / .35):
            rect(c, -340, -100, 680, 200, 0xFFFFFFFF, 40); draw_text(c, "29 FEBRERO", 0, 32, 96, INK, shadow=False)
            q = ease_out(clamp((lt - .9) / .3)); c.drawLine(-270, 0, -270 + 540 * q, 0, stroke(0xDDFF2D3F, 14)); c.restore()
        return
    if sid == "s2":
        snow(c, t, 60, 5, .6); K.glow(c, W / 2, 1060, 520, GOLD, .5)
        leaf(c, W / 2, 1010, K.ease_back(clamp(lt / .4), 1.7) * 1.08, t, "25", "DICIEMBRE", 3 * math.sin(t * 2))
        n = int(410 * ease_out(clamp((lt - d * .45) / 1.0)))
        if lt > d * .40:
            K.emoji(c, "👶", 250, 1480, 190, rot=8 * math.sin(t * 5)); draw_text(c, str(n), 640, 1530, 240, GOLD, outline=14); draw_text(c, "bebés en 2020", W / 2, 1660, 70, WHITE, outline=9)
        return
    if sid == "s3":
        k = ease_out(clamp((lt - .1) / 1.1)); base = 1640
        for x, v, col, lab, em in ((300, 410, GOLD, "25 DIC", "🎄"), (780, 927, CYAN, "DÍA NORMAL", "📆")):
            h = 720 * v / 927 * k; rect(c, x - 150, base - h, 300, h, col, 34); draw_text(c, str(int(v * k)), x, base - h + 110, 110, INK, shadow=False)
            draw_text(c, lab, x, base + 80, 58, WHITE, outline=8)
        K.emoji(c, "🎄", 300, base - 720 * 410 / 927 * k - 110, 170, rot=5 * math.sin(t * 4))
        return
    if sid == "s4":
        for i, (lab, day, mon, col, a) in enumerate((("1.º", "25", "DICIEMBRE", GOLD, .0), ("2.º", "1", "ENERO", CYAN, d * .56), ("3.º", "6", "ENERO", PINK, d * .80))):
            if i == 0:
                if lt < d * .52:
                    K.emoji(c, "🏥", W / 2, 1060, 380 + 10 * math.sin(t * 4)); K.emoji(c, "📅", W / 2 + 230, 1280, 10)
                    if pop(c, W / 2, 1420, (lt - .4) / .35):
                        rect(c, -400, -100, 800, 200, 0xF0101030, 40); draw_text(c, "FESTIVO:", 0, -18, 64, GOLD, shadow=False); draw_text(c, "MENOS PARTOS PROGRAMADOS", 0, 56, 50, WHITE, shadow=False); c.restore()
                    continue
            if lt >= (a if i else d * .52):
                if pop(c, (W / 2, 260, 820)[i], (980, 1400, 1400)[i], (lt - (a if i else d * .52)) / .35):
                    leaf(c, 0, 0, (.92, .74, .74)[i], t, day, mon); rect(c, -90, 150 if i else 190, 180, 90, col, 45); draw_text(c, lab, 0, (150 if i else 190) + 66, 62, INK, shadow=False); c.restore()
        return
    if sid == "s5":
        sh = 8 * math.sin(t * 30) * clamp((lt - d * .6) * 4) * clamp((d - lt) * 3)
        K.emoji(c, "🎁", W / 2 + sh, 1320, 440); K.emoji(c, "🎂", 200, 960 + 14 * math.sin(t * 4), 240, rot=-8); K.emoji(c, "🎄", 880, 960 + 14 * math.sin(t * 4 + 2), 240, rot=8)
        for x0 in (200, 880):
            p = skia.Path(); p.moveTo(x0, 1090); p.quadTo(x0, 1240, W / 2 + (-200 if x0 < 500 else 200), 1260); c.drawPath(p, stroke(with_alpha(WHITE, .8), 10))
        if pop(c, W / 2, 1660, (lt - d * .55) / .35):
            rect(c, -330, -76, 660, 152, RED, 40); draw_text(c, "¡VALE POR LOS 2!", 0, 26, 76, WHITE, shadow=False); c.restore()
        return
    snow(c, t, 60, 5, .6)
    for i, x in enumerate((330, 750)):
        K.emoji(c, "🎁", x, 910 + 26 * abs(math.sin(t * 5 + i)), 250, rot=8 * math.sin(t * 5 + i * 2))


V5501 = dict(slug="5501_cumple_menos_frecuente", accent=GOLD, drone=0.02, scene=s_cum, mood="luz", music=0.045, voices=K.VOICES,
             send="A QUIEN CUMPLE EN NAVIDAD", rehook=("s5", "Y LO PEOR…"), sfx=[("s2", .1, "bell", .16), ("s1", .9, "click", .25)], segs=[
    dict(id="h", who="nar", say="¿Qué día del año nace menos gente en España? A lo mejor, es el tuyo.", cap="El día con *MENOS CUMPLEAÑOS*", hold=0.1),
    dict(id="s1", who="nar", cut=True, say="No es el veintinueve de febrero, y faltan solo ocho días.", cap="Faltan *8 DÍAS*", hold=0.2),
    dict(id="s2", who="nar", cut=True, say="Es el veinticinco de diciembre. En dos mil veinte, en toda España, nacieron cuatrocientos diez bebés.", cap="Es *NAVIDAD*", hold=0.3),
    dict(id="s3", who="nar", cut=True, say="Un día normal de ese año, nacían más de novecientos.", cap="Menos de *LA MITAD*", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Es que en festivo se programan menos partos. Por eso detrás van Año Nuevo, y Reyes.", cap="En *FESTIVO* | nacen *MENOS*", hold=0.4),
    dict(id="s5", who="nar", cut=True, say="Y quien nace ese día, lleva toda la vida oyendo: este regalo, te vale por los dos.", cap="Un regalo | *POR LOS DOS*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien cumple años en Navidad, y dile que este año le debes dos regalos.", cap="Le debes | *DOS REGALOS*"),
])


def ov_cum(c, t, P):
    sid, lt, d = seg(P, t)
    if sid in ("s2", "s3") and lt > .5:
        K.tag(c, W / 2, 1850, "DATOS DEL INE, 2020 · MEDIA: 927 AL DÍA", lt - .5, accent=WHITE, size=30)


# ============================ 5502 REFRANES CON EMOJIS
REF = [("🐦✋💯", "MÁS VALE PÁJARO EN MANO", "QUE CIENTO VOLANDO"), ("🦐😴🌊", "CAMARÓN QUE SE DUERME", "SE LO LLEVA LA CORRIENTE"),
       ("🐴🎁🦷", "A CABALLO REGALADO", "NO LE MIRES EL DIENTE"), ("🏠🔨🔪", "EN CASA DEL HERRERO", "CUCHILLO DE PALO")]
BG = [(0xFF7A2E0E, 0xFF2A0D05), (0xFF0B5A7A, 0xFF04202E), (0xFF2E6B2A, 0xFF0C2410), (0xFF5B1B6E, 0xFF1B0724)]


def refran(c, t, i, lt, left=None, show=0.0):
    rebus(c, REF[i][0], t, lt + .6, y=980)
    if left is not None:
        ring(c, W / 2, 1400, 120, left, GOLD if left > .34 else RED); draw_text(c, str(max(1, math.ceil(left * 3))), W / 2, 1444, 130, WHITE, shadow=False)
    if show > 0 and pop(c, W / 2, 1400, show / .3):
        rect(c, -490, -130, 980, 260, 0xFFFFF3D6, 40); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-476, -116, 952, 232), 30, 30), stroke(0xFF9A2338, 6))
        draw_text(c, REF[i][1], 0, -16, 60, INK, shadow=False); draw_text(c, REF[i][2], 0, 74, 60, 0xFF9A2338, shadow=False); c.restore()


def s_ref(c, t, P, V):
    sid, lt, d = seg(P, t)
    i = {"h": 0, "a1": 0, "q2": 1, "a2": 1, "q3": 2, "a3": 2, "q4": 3, "a4": 3, "cta": 3}[sid]
    vgrad(c, *BG[i])
    for j in range(16):  # fondo: rombos de mantel que bajan
        q = random.Random(j); yy = (q.uniform(0, H) + t * 60) % (H + 200) - 100; x = q.uniform(0, W)
        c.save(); c.translate(x, yy); c.rotate(45 + t * 12); rect(c, -40, -40, 80, 80, 0x14FFFFFF, 12); c.restore()
    if sid == "cta":
        K.emoji(c, "👵", W / 2, 900, 300, rot=6 * math.sin(t * 5)); return
    sg = [x for x in P["segs"] if x["id"] == sid][0]
    if sid == "h" or sid[0] == "q":
        a = sg["speech"][1]; left = clamp((sg["b"] - t) / (sg["b"] - a)) if t > a else 1.0
        refran(c, t, i, 9 if sid == "h" else lt, left)
    else:
        refran(c, t, i, 9, None, lt + .02)
    K.emoji(c, "👵", 540 + 330 * math.sin(t * .9), 1690, 240, rot=7 * math.sin(t * 6))
    for j in range(4):
        done = j < i or (j == i and sid[0] == "a"); c.drawCircle(W / 2 - 135 + j * 90, 780, 22, fill(GOLD if done else 0x44FFFFFF))


V5502 = dict(slug="5502_refranes_emojis", accent=GOLD, drone=0.015, scene=s_ref, mood="luz", music=0.05, voices=K.VOICES,
             send="A TU MADRE O A TU ABUELA", rehook=None,
             sfx=[(s, f"e{x}", "tick", .22) for s in ("h", "q2", "q3", "q4") for x in (.1, .8, 1.5)] + [(s, .0, "bell", .10) for s in ("a1", "a2", "a3", "a4")], segs=[
    dict(id="h", who="nar", say="¿Qué refrán es este? Son cuatro, y el último solo lo sacan las abuelas.", cap="¿Qué *REFRÁN* es?", hold=2.1),
    dict(id="a1", who="nar", cut=True, say="Más vale pájaro en mano, que ciento volando.", cap="El *FÁCIL*", hold=0.1),
    dict(id="q2", who="nar", cut=True, say="¿Y este otro?", cap="Refrán *2*", hold=2.1),
    dict(id="a2", who="nar", cut=True, say="Camarón que se duerme, se lo lleva la corriente.", cap="¡El *CAMARÓN*!", hold=0.1),
    dict(id="q3", who="nar", cut=True, say="Este ya se complica un poco.", cap="Refrán *3*", hold=2.1),
    dict(id="a3", who="nar", cut=True, say="A caballo regalado, no le mires el diente.", cap="¡El *CABALLO*!", hold=0.1),
    dict(id="q4", who="nar", cut=True, say="Y ahora, el de las abuelas.", cap="El de las *ABUELAS*", hold=2.3),
    dict(id="a4", who="nar", cut=True, say="En casa del herrero, cuchillo de palo.", cap="¿Lo *SABÍAS*?", hold=0.2),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a tu madre o a tu abuela, a ver si te gana. ¿Cuántos has sacado tú?", cap="¿Cuántos | *HAS SACADO*?"),
])


# ============================ 5503 LA PALABRA CLAVE FAMILIAR
def phone_band(V):
    def extra(m, P):
        q = P["vo"]["q"]; n = min(len(q), len(m.buf)); f = sosfilt(butter(4, [420, 3000], "band", fs=K.SR, output="sos"), q[:n])
        f = np.tanh(f * 3.0) * .5; m.buf[:n] += f * (np.abs(q[:n]).max() + 1e-9) / (np.abs(f).max() + 1e-9) * .9 - q[:n]
    return extra


def vlevel(P, t, who):
    i = int(t * K.SR); a = P["vo"][who][max(0, i - 900):i + 900]
    return float(np.sqrt((a ** 2).mean())) * 5 if len(a) else 0.0


def call(c, t, P, name, sub, who="q", col=GREEN, y=0):
    rect(c, 110, 730 + y, 860, 1080, 0xFF101A33, 70); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(110, 730 + y, 860, 1080), 70, 70), stroke(0xFF33457A, 8))
    lv = min(1, vlevel(P, t, who))
    for i in range(3):
        c.drawCircle(W / 2, 960 + y, 130 + 40 * i + 70 * lv, stroke(with_alpha(col, .5 - .14 * i), 8))
    c.drawCircle(W / 2, 960 + y, 124, fill(0xFF2A3A6A)); K.emoji(c, "👦", W / 2, 960 + y, 170)
    draw_text(c, name, W / 2, 1210 + y, 92, WHITE, shadow=False); draw_text(c, sub, W / 2, 1280 + y, 40, col, shadow=False)
    for i in range(27):
        h = 14 + 190 * lv * abs(math.sin(i * 1.3 + t * 17) * math.cos(i * .7 - t * 9)); rect(c, 200 + i * 25.5, 1410 + y - h / 2, 15, h, col, 7)
    for x, cc, r in ((330, RED, 135), (750, GREEN, 0)):
        c.drawCircle(x, 1650 + y, 88 + (6 * math.sin(t * 9) if r == 0 else 0), fill(cc)); K.emoji(c, "📞", x, 1650 + y, 88, rot=r)


def bot(c, x, y, s, t, lv):
    c.save(); c.translate(x, y); c.scale(s, s); K.emoji(c, "🤖", 0, 12 * math.sin(t * 3), 520 + 40 * lv); c.restore()


def s_voz(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF1C2A5E, 0xFF060814)
    if sid == "h":
        call(c, t, P, "TU HIJO", "LLAMADA DE NÚMERO DESCONOCIDO", col=GREEN); return
    if sid == "s1":
        vgrad(c, 0xFF4A0D1C, 0xFF10040A); lv = min(1, vlevel(P, t, "nar")); k = clamp(lt / .3)
        K.glow(c, W / 2, 1130, 560, RED, .5); bot(c, W / 2, 1130, K.ease_back(k, 1.7), t, lv)
        for i in range(31):
            h = 14 + 190 * lv * abs(math.sin(i * 1.3 + t * 17) * math.cos(i * .7 - t * 9)); rect(c, 148 + i * 25.5, 1580 - h / 2, 15, h, PINK, 7)
        if lt > d * .60 and pop(c, W / 2, 1740, (lt - d * .60) / .3):
            rect(c, -390, -70, 780, 140, RED, 40); draw_text(c, "ESTA VOZ TAMBIÉN", 0, 24, 68, WHITE, shadow=False); c.restore()
        return
    if sid == "s2":
        k = ease_io(clamp((lt - .2) / (d * .5)))
        K.emoji(c, "🎬", 220, 1010, 240, rot=5 * math.sin(t * 4)); draw_text(c, "TU VÍDEO", 220, 1210, 54, WHITE, outline=8)
        K.emoji(c, "🤖", 540, 1010, 260, rot=6 * math.sin(t * 7)); draw_text(c, "TU VOZ", 540, 1210, 54, PINK, outline=8)
        for i in range(9):
            q = (t * .9 + i / 9) % 1; x = 220 + 320 * q; rect(c, x, 1010 - 14 - 40 * abs(math.sin(i * 2 + t * 6)), 10, 28 + 80 * abs(math.sin(i * 2 + t * 6)), with_alpha(CYAN, 1 - abs(q - .5) * 1.6), 5)
        mum(c, 860, 1080, .72, t); draw_text(c, "TU MADRE", 860, 1390, 54, WHITE, outline=8)
        if lt > d * .5:
            for i in range(3):
                q = (t * 1.3 + i / 3) % 1; c.drawArc(skia.Rect(620 - 60 * q, 1000 - 110 * q, 660 + 100 * q, 1020 + 110 * q), -40, 80, False, stroke(with_alpha(RED, 1 - q), 10))
        if pop(c, W / 2, 1600, (lt - d * .5) / .35):
            rect(c, -400, -90, 800, 180, 0xFF1F2E5E, 44); draw_text(c, "«Mamá, necesito dinero»", 0, 22, 66, WHITE, shadow=False); c.restore()
        return
    if sid == "s3":
        K.glow(c, W / 2, 1180, 520, GOLD, .5); s = 1 + .03 * math.sin(t * 5)
        for i, (em, x) in enumerate((("👵", 190), ("👨", 420), ("👩", 660), ("👧", 890))):
            K.emoji(c, em, x, 1560 + 12 * math.sin(t * 5 + i), 190)
        if pop(c, W / 2, 1130, lt / .4):
            c.scale(s, s); rect(c, -420, -210, 840, 420, GOLD, 60); K.emoji(c, "🔑", 0, -90, 170, rot=10 * math.sin(t * 4)); draw_text(c, "PALABRA CLAVE", 0, 90, 88, INK, shadow=False); draw_text(c, "SOLO DE VUESTRA FAMILIA", 0, 162, 50, 0xFF7A1F1F, shadow=False); c.restore()
        return
    if sid == "s4":
        txt = "LA CROQUETA ES AZUL"; n = int(len(txt) * clamp((lt - d * .32) / (d * .42)))
        c.save(); c.translate(W / 2, 1080); c.rotate(10 * math.sin(t * 5)); K.glow(c, 0, 0, 330, CYAN, .7); c.drawOval(skia.Rect(-230, -125, 230, 125), fill(0xFF2F7BE8)); q = random.Random(4)
        for _ in range(70):
            a = q.uniform(0, 6.28); r = q.random() ** .5; c.drawCircle(215 * r * math.cos(a), 112 * r * math.sin(a), q.uniform(4, 10), fill(q.choice([0xFF7FB4FF, 0xFF1D57B8, 0xFFA9CEFF])))
        for sx in (-60, 60):
            c.drawCircle(sx, -10, 24, fill(WHITE)); c.drawCircle(sx + 6 * math.sin(t * 2), -8, 12, fill(INK))
        m = skia.Path(); m.addArc(skia.Rect(-40, 10, 40, 66), 10, 160); c.drawPath(m, stroke(INK, 9)); c.restore()
        rect(c, 90, 1390, W - 180, 200, 0xFF101A33, 44); draw_text(c, txt[:n] + ("|" if int(t * 4) % 2 else " "), W / 2, 1516, 74, GOLD, shadow=False); draw_text(c, "(ESTA YA NO VALE: INVENTAD LA VUESTRA)", W / 2, 1670, 42, WHITE, shadow=False)
        return
    if sid == "s5":
        rows = (("❓", "¿NO SABE LA CLAVE?", 0, GOLD), ("📵", "CUELGA", d * .42, RED), ("📱", "LLAMA TÚ AL DE SIEMPRE", d * .62, GREEN))
        for i, (em, tx, a, col) in enumerate(rows):
            if pop(c, W / 2, 880 + i * 290, (lt - a) / .35):
                rect(c, -450, -115, 900, 230, 0xFF101A33, 50); rect(c, -450, -115, 26, 230, col, 13); K.emoji(c, em, -335, 0, 150, rot=7 * math.sin(t * 6 + i)); draw_text(c, tx, 85, 24, (62, 92, 50)[i], WHITE if i else GOLD, shadow=False); c.restore()
        return
    for i, em in enumerate("👵👨👩👧"):
        K.emoji(c, em, 240 + i * 200, 910 + 16 * math.sin(t * 6 + i), 170)


V5503 = dict(slug="5503_palabra_clave_familia", accent=GOLD, drone=0.02, scene=s_voz, mood="misterio", music=0.04,
             voices=dict(K.VOICES, q=("supertonic:4", 1.12)), send="AL GRUPO DE LA FAMILIA", rehook=None, sfx=[("s5", .0, "bubble", .2), ("s3", .1, "bell", .10)], segs=[
    dict(id="h", who="q", say="Mamá, soy yo. He perdido el móvil, y necesito dinero.", cap="«Mamá, *SOY YO*»", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="Esa voz no es de nadie, la ha hecho un ordenador. Y la mía, también.", cap="Esa voz es *FALSA*", hold=0.4),
    dict(id="s2", who="nar", cut=True, say="Con unos segundos de un vídeo tuyo, pueden copiar tu voz, y llamar a tu madre.", cap="Pueden copiar | *TU VOZ*", hold=0.2),
    dict(id="s3", who="nar", cut=True, say="La Policía y el Incibe recomiendan una cosa: una palabra clave, que solo sepa vuestra familia.", cap="Una *PALABRA CLAVE*", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Vale cualquier frase absurda, como: la croqueta es azul.", cap="Cuanto más *ABSURDA*, | *MEJOR*", hold=0.4),
    dict(id="s5", who="nar", cut=True, say="Si llaman pidiendo dinero y no la saben, cuelga, y llama tú al número de siempre.", cap="Cuelga y *LLAMA TÚ*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a tu familia, y elegid la vuestra todos juntos en Nochebuena.", cap="Elegidla en | *NOCHEBUENA*"),
])


def ov_voz(c, t, P):
    sid, lt, d = seg(P, t)
    if sid in ("s3", "s5") and lt > .5:
        K.tag(c, W / 2, 1850, "POLICÍA NACIONAL E INCIBE · VÍA ¡HOLA! Y TELECINCO", lt - .5, accent=WHITE, size=28)


# ============================ 5504 ¿RECONOCES ESTOS SONIDOS?
SR = K.SR
RD = [1.8, 2.45, 2.1, 3.1]


def bp(x, lo, hi):
    return sosfilt(butter(4, [lo, hi], "band", fs=SR, output="sos"), x)


def retro(k):
    """v58: 0 tele sin señal · 1 teléfono de rueda · 2 impresora matricial · 3 módem. Devuelve (onda, ángulo_dial(t))."""
    rng = np.random.default_rng(7 + k); n = int(RD[k] * SR); tt = np.arange(n) / SR; out = np.zeros(n)

    def add(a, w):
        i = int(a * SR); j = min(n, i + len(w)); out[i:j] += w[:j - i]
    if k == 0:
        out = bp(rng.normal(0, 1, n), 300, 9000) * (.9 + .1 * np.sin(tt * 40)) + .12 * np.sin(2 * np.pi * 50 * tt)
    elif k == 1:
        for a, dig in ROT:
            wind, ret = .045 * dig + .12, dig * .1
            z = np.arange(int(wind * SR)) / SR; add(a, bp(rng.normal(0, 1, len(z)), 900, 2600) * (.25 + .75 * (np.sin(2 * np.pi * 62 * z) > .5)) * .55)
            z = np.arange(int((ret + .05) * SR)) / SR; add(a + wind + .04, bp(rng.normal(0, 1, len(z)), 500, 1500) * .28)
            for p in range(dig):
                z = np.arange(int(.05 * SR)) / SR; cl = (np.sin(2 * np.pi * 1350 * z) + .8 * np.sin(2 * np.pi * 2900 * z) + .5 * rng.normal(0, 1, len(z))) * np.exp(-z * 110); add(a + wind + .04 + p * .1, 1.9 * cl)
            z = np.arange(int(.08 * SR)) / SR; add(a + wind + .04 + ret, 2.6 * np.sin(2 * np.pi * 420 * z) * np.exp(-z * 60))
    elif k == 2:
        for i in range(5):
            a = i * .48; z = np.arange(int(.36 * SR)) / SR; f = (1150, 1010)[i % 2]
            needle = np.sign(np.sin(2 * np.pi * f * z)) * .5 + np.sin(2 * np.pi * f * 2.01 * z) * .5 + .35 * rng.normal(0, 1, len(z))
            gate = np.repeat(rng.random(len(z) // 900 + 1) > .16, 900)[:len(z)]; add(a, bp(needle, 600, 6500) * (.25 + .75 * gate) * np.minimum(1, z / .01))
            z = np.arange(int(.08 * SR)) / SR; add(a + .37, np.sign(np.sin(2 * np.pi * 180 * z)) * .55)
    else:
        z = np.arange(int(.25 * SR)) / SR; add(0, .6 * np.sin(2 * np.pi * 425 * z))
        DT = {"9": (852, 1477), "1": (697, 1209), "5": (770, 1336), "3": (697, 1477), "0": (941, 1336), "8": (852, 1336)}
        for i, ch in enumerate("915308"):
            z = np.arange(int(.075 * SR)) / SR; f1, f2 = DT[ch]; add(.28 + i * .1, .55 * (np.sin(2 * np.pi * f1 * z) + np.sin(2 * np.pi * f2 * z)))
        z = np.arange(int(.5 * SR)) / SR; add(.95, .8 * np.sin(2 * np.pi * 2100 * z + np.pi * (z > .25)))
        z = np.arange(int(.35 * SR)) / SR; add(1.47, .7 * np.sin(2 * np.pi * np.cumsum(np.where(np.sin(2 * np.pi * 18 * z) > 0, 1180, 980)) / SR) + .4 * np.sin(2 * np.pi * 1850 * z))
        z = np.arange(int(.32 * SR)) / SR; add(1.84, .9 * np.sin(2 * np.pi * np.cumsum(500 + 1900 * np.abs(np.sin(2 * np.pi * 3.1 * z))) / SR) + .3 * np.sin(2 * np.pi * 1200 * z))
        z = np.arange(int(1.14 * SR)) / SR; add(2.16, 1.5 * bp(rng.normal(0, 1, len(z)), 450, 3300) * (1 + .5 * np.sign(np.sin(2 * np.pi * 7 * z)) * (z < .45)) + .25 * np.sin(2 * np.pi * 1800 * z))
    out *= np.minimum(1, np.minimum(tt / .02, (RD[k] - tt) / .05).clip(0))
    rms = np.sqrt((out ** 2).mean()); return np.tanh(out / rms * .55) * .8


ROT = [(0.05, 6), (1.15, 7)]
SND = [retro(i) for i in range(4)]
QS = ["q1", "q2", "q3", "q4"]


def sstart(P, i):
    return [s for s in P["segs"] if s["id"] == QS[i]][0]["speech"][1] + .10


def retro_hook(V):
    def extra(m, P):
        tt = np.arange(len(m.buf)) / SR
        for i, w in enumerate(SND):
            a = sstart(P, i); g = np.clip(np.minimum((tt - a) / .05, (a + RD[i] - tt) / .05), 0, 1); m.buf *= 1 - .95 * g
            j = int(a * SR); m.buf[j:j + len(w)] += .30 * w
            A = [s for s in P["segs"] if s["id"] == f"a{i + 1}"][0]["speech"]; L = int((A[1] - A[0]) * SR)  # sigue bajito bajo la respuesta
            lo = np.tile(w, 3)[:L] * np.clip(np.linspace(1, 0, L), 0, 1) * .035; j = int(A[0] * SR); m.buf[j:j + L] += lo
    return extra


def dial_ang(u):
    for a, dig in ROT:
        wind, ret = .045 * dig + .12, dig * .1; mx = 30 * (dig + 1)
        if a <= u < a + wind:
            return mx * (u - a) / wind
        if u < a + wind + .04 and u >= a:
            return mx
        if a <= u < a + wind + .04 + ret:
            return mx * (1 - (u - a - wind - .04) / ret)
    return 0.0


def tv(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    for sx in (-1, 1):
        c.drawLine(0, -250, sx * 170, -430, stroke(0xFFB8BCC8, 10)); c.drawCircle(sx * 170, -430, 14, fill(0xFFE4E7EF))
    rect(c, -390, -260, 780, 560, 0xFF6B3F22, 50); rect(c, -360, -230, 720, 500, 0xFF8A5430, 40); rect(c, -330, -200, 520, 440, 0xFF15110F, 70)
    n = np.random.default_rng(int(t * 30)).integers(0, 255, (44, 52), dtype=np.uint8)
    n = (n * (.75 + .25 * np.sin(np.arange(44) * .5 + t * 9))[:, None]).astype(np.uint8); im = skia.Image.fromarray(np.dstack([n, n, n, np.full_like(n, 255)]).copy())
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(-312, -182, 172, 222), 60, 60), True); c.drawImageRect(im, skia.Rect(-312, -182, 172, 222), skia.SamplingOptions(skia.FilterMode.kNearest)); c.restore()
    for yy in (-130, -10):
        c.drawCircle(275, yy, 48, fill(0xFF2B1B10)); c.drawLine(275, yy, 275 + 34 * math.cos(yy), yy + 34 * math.sin(yy), stroke(0xFFE9D7B0, 9))
    for i in range(5):
        rect(c, 225, 80 + i * 28, 100, 12, 0xFF2B1B10, 6)
    c.restore()


def phone(c, x, y, s, u):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-230, -150); p.lineTo(230, -150); p.cubicTo(300, -60, 370, 180, 380, 300); p.lineTo(-380, 300); p.cubicTo(-370, 180, -300, -60, -230, -150); p.close(); c.drawPath(p, fill(0xFFC41E2E))
    rect(c, -360, -285, 720, 110, 0xFFA01524, 55); rect(c, -400, -300, 190, 170, 0xFFC41E2E, 60); rect(c, 210, -300, 190, 170, 0xFFC41E2E, 60); rect(c, -190, -190, 50, 60, 0xFFA01524, 10); rect(c, 140, -190, 50, 60, 0xFFA01524, 10)
    c.drawCircle(0, 70, 205, fill(0xFFF4EFE2)); a0 = dial_ang(u)
    for i in range(10):
        an = math.radians(-60 - i * 30); c.drawCircle(150 * math.cos(an), 70 + 150 * math.sin(an), 33, fill(0xFFFFFFFF)); draw_text(c, str((i + 1) % 10), 150 * math.cos(an), 70 + 150 * math.sin(an) + 15, 42, INK, shadow=False)
    c.save(); c.translate(0, 70); c.rotate(a0); q = skia.Path(); q.addCircle(0, 0, 198); q.setFillType(skia.PathFillType.kEvenOdd)
    for i in range(10):
        an = math.radians(-60 - i * 30); q.addCircle(150 * math.cos(an), 150 * math.sin(an), 33)
    c.drawPath(q, fill(0x99C9CDD8)); c.drawPath(q, stroke(0xFF8A90A0, 4)); c.restore()
    c.drawCircle(0, 70, 78, fill(0xFFC41E2E)); c.drawLine(168, 190, 205, 232, stroke(0xFFE4E7EF, 16)); c.restore()


def printer(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s); sc = (t / .48 * 34) % 68
    c.save(); c.clipRect(skia.Rect(-300, -430, 300, 40)); rect(c, -300, -430, 600, 480, 0xFFFDFDF6)
    for i in range(-1, 9):
        yy = -430 + i * 68 - sc + 68
        rect(c, -250, yy, 500, 34, 0xFFCDEBD0)
        for j in range(3):
            q = random.Random(i + int(t / .96 * 1) + j * 9); rect(c, -230 + j * 160, yy + 11, q.uniform(60, 140), 10, 0xFF55605A, 3)
        for sx in (-276, 276):
            c.drawCircle(sx, yy + 17, 10, fill(0xFF2A2340)); c.drawCircle(sx, yy + 51, 10, fill(0xFF2A2340))
    c.restore()
    rect(c, -400, 10, 800, 260, 0xFFD9D0B8, 34); rect(c, -360, 40, 720, 70, 0xFF3A362E, 16); hx = -320 + 560 * (.5 + .5 * math.sin(t * 13)); rect(c, hx, 30, 80, 90, 0xFF8A2A2A, 12)
    for i in range(3):
        c.drawCircle(240 + i * 50, 190, 14, fill(GREEN if (i + int(t * 8)) % 3 else 0xFF6A6A5A))
    c.restore()


def modem(c, x, y, s, t, k):
    c.save(); c.translate(x, y); c.scale(s, s); rect(c, -390, -370, 780, 600, 0xFFD9D0B8, 44); rect(c, -340, -320, 680, 490, 0xFF0B5A6E, 24); rect(c, -120, 230, 240, 50, 0xFFB8AE94); rect(c, -260, 276, 520, 40, 0xFFD9D0B8, 16)
    rect(c, -280, -230, 560, 310, 0xFFC6C6C6, 6); rect(c, -270, -220, 540, 56, 0xFF12207A); draw_text(c, "INTERNET · 56K", 0, -176, 40, WHITE, shadow=False)
    draw_text(c, "CONECTANDO" + "." * (1 + int(t * 3) % 3) if k < 1 else "¡SE CORTÓ!", 0, -80, 56, INK if k < 1 else 0xFFB3121F, shadow=False)
    rect(c, -230, -30, 460, 50, WHITE, 4)
    for i in range(int(12 * clamp(k if k < 1 else 0))):
        rect(c, -224 + i * 38, -24, 32, 38, 0xFF12207A)
    c.restore()


def thing(c, i, x, y, s, t, u, k=0.0):
    if i == 0:
        tv(c, x, y, s, t)
    elif i == 1:
        phone(c, x, y, s, u % 2.5)
    elif i == 2:
        printer(c, x, y, s, t)
    else:
        modem(c, x, y, s, t, k)


COLS = [GREEN, CYAN, GOLD, PINK]


def s_ret(c, t, P, V):
    sid, lt, d = seg(P, t)
    vgrad(c, 0xFF3A1D5E, 0xFF0C0618)
    for j in range(9):  # rejilla retro que avanza
        yy = 1300 + 620 * ((j + (t * 1.2) % 1) / 9) ** 2; c.drawLine(0, yy, W, yy, stroke(0x44FF7AB8, 3))
    for j in range(-8, 9):
        c.drawLine(W / 2 + j * 60, 1300, W / 2 + j * 260, H, stroke(0x33FF7AB8, 3))
    if sid == "h":
        for i, (x, y) in enumerate(((290, 960), (790, 960), (290, 1480), (790, 1480))):
            thing(c, i, x, y + 12 * math.sin(t * 4 + i), .54, t, t, .4)
        return
    if sid[0] == "q":
        i = int(sid[1]) - 1; u = t - sstart(P, i); on = 0 <= u < RD[i]; col = COLS[i]
        K.glow(c, W / 2, 1180, 440, col, .25 + (.35 if on else 0)); p = skia.Path(); w = SND[i]; b = int(clamp(u, 0, RD[i] - .03) * SR) if on else 0
        for j in range(240):
            v = w[min(len(w) - 1, b + j * 5)] if on else .03 * math.sin(j * .3 + t * 10)
            x = j / 239 * W; y = 1180 + 250 * v * math.sin(math.pi * j / 239); p.moveTo(x, y) if j == 0 else p.lineTo(x, y)
        c.drawPath(p, stroke(col, 8)); s = 1 + .06 * math.sin(t * 9)
        c.save(); c.translate(W / 2, 1180); c.scale(s, s); c.drawCircle(0, 0, 130, fill(0xE6120A24)); c.drawCircle(0, 0, 130, stroke(col, 10)); draw_text(c, str(i + 1), 0, 62, 180, col, shadow=False); c.restore()
        draw_text(c, "¿QUÉ SUENA?", W / 2, 840, 92, WHITE, outline=12)
        rect(c, 190, 1640, 700, 26, 0x44FFFFFF, 13); rect(c, 190, 1640, 700 * clamp(u / RD[i]), 26, col, 13)
        return
    if sid[0] == "a":
        i = int(sid[1]) - 1; k = K.ease_back(clamp((lt + .05) / .35), 1.6); K.glow(c, W / 2, 1230, 560, COLS[i], .45)
        cut = 1.0 if i == 3 and lt > d * .78 else .3 + .6 * lt / d; thing(c, i, W / 2 + (9 * math.sin(t * 50) if cut >= 1 else 0), 1260, 1.08 * k, t, lt, cut)
        if cut >= 1:
            K.emoji(c, "📞", 860, 1600, 230, rot=10 * math.sin(t * 20))
        return
    thing(c, 3, W / 2, 900, .42, t, t, .5)


V5504 = dict(slug="5504_sonidos_que_ya_no_suenan", accent=PINK, drone=0.015, scene=s_ret, mood="luz", music=0.04, voices=K.VOICES,
             send="A QUIEN TAMBIÉN SE ACUERDE", rehook=None, segs=[
    dict(id="h", who="nar", say="Si reconoces estos cuatro sonidos, ya tienes una edad.", cap="¿*RECONOCES* estos 4 sonidos?", hold=0.05),
    dict(id="q1", who="nar", cut=True, say="Empezamos por el más fácil.", cap="Sonido *1*", hold=RD[0] + .15),
    dict(id="a1", who="nar", cut=True, say="La tele, cuando ya no echaban nada.", cap="La tele *SIN SEÑAL*", hold=0.05),
    dict(id="q2", who="nar", cut=True, say="Segundo sonido.", cap="Sonido *2*", hold=RD[1] + .15),
    dict(id="a2", who="nar", cut=True, say="El teléfono de rueda, y si te equivocabas, a empezar de nuevo.", cap="El teléfono | *DE RUEDA*", hold=0.05),
    dict(id="q3", who="nar", cut=True, say="El tercero, es difícil.", cap="Sonido *3*", hold=RD[2] + .15),
    dict(id="a3", who="nar", cut=True, say="La impresora del papel con agujeritos.", cap="La de los *AGUJERITOS*", hold=0.05),
    dict(id="q4", who="nar", cut=True, say="Y el último, es historia.", cap="Sonido *4*", hold=RD[3] + .15),
    dict(id="a4", who="nar", cut=True, say="Internet conectándose, hasta que tu madre descolgaba el teléfono.", cap="¡*MAMÁ*, | *CUELGA*!", hold=0.5),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien también se acuerde. ¿Cuántos has reconocido?", cap="¿Cuántos | *RECONOCES*?"),
])
no = lambda c, t, P: None
VIDEOS = {"5501": V5501, "5502": V5502, "5503": V5503, "5504": V5504}
OVS = {"5501": ov_cum, "5502": no, "5503": ov_voz, "5504": no}
EXTRA = {"5503": phone_band, "5504": retro_hook}


def make_scene(k, V):
    def scene(c, t, P):
        V["scene"](c, t, P, V); OVS[k](c, t, P)
    return scene


if __name__ == "__main__":
    arg = sys.argv[1]
    if arg == "check":
        sys.path.insert(0, '/home/claude/tts2'); import check_voice
        for k, V in VIDEOS.items():
            if len(sys.argv) > 2 and k not in sys.argv[2].split(","):
                continue
            for who in ("nar", "q"):
                vo = V["voices"][who]; ss = [s for s in V["segs"] if s["who"] == who]
                if ss:
                    print(k, who, check_voice.check(ss, speed=vo[1], voice=vo[0]), flush=True)
        print("FALLBACK", getattr(K.voice, "FALLBACK_USED", None)); raise SystemExit
    if arg == "dur":
        for k, V in VIDEOS.items():
            P = K.plan(V); print(k, round(P["total"], 1), {kk: round(v[0], 1) for kk, v in P["tl"].items()}); K.hook_lint(V)
        raise SystemExit
    pv = None
    if len(sys.argv) > 2:
        pv = "auto" if sys.argv[2] == "p" else [float(x) for x in sys.argv[2].split(",")]
    for k in (list(VIDEOS) if arg == "all" else arg.split(",")):
        V = VIDEOS[k]; K.run(V, make_scene(k, V), OUT, preview=pv, extra_audio=EXTRA[k](V) if k in EXTRA else None)
