"""Producción 19/12/2026 — RETO 10.000, día 20 (sábado). Todo 2D salvo la ciudad. Voz: core.VOICES (supertonicR:5); Hugging Face sigue con 403.
LECTURA 18/12: el truco que NECESITA a otra persona ('pídele solo el animal') = 13 envíos en 1.605 de alcance (8,1/1k), el mejor de las pruebas en directo;
  la noche más larga se hundió (298): el cielo solo funciona con Nochebuena/plan. → Hoy TODOS los vídeos necesitan a otra persona para funcionar.
MEJORA DEL DÍA (motor v60): `gift()`/`gift_grid()` (regalos que se abren), `karaoke()` (texto que se lee a ritmo con metrónomo), `psychic_table()` y TOWER en la ciudad.
  5701 EXPLOTAR · CIELO + PLAN CON ALGUIEN LEJOS: la cita de Nochebuena a las 21:00. Superluna: llena 24/12 02:28, 356.700 km (elfolio.es 12/12/2026); altura y
       azimut a las 21:00 calculados con PyEphem (todas las ciudades probadas, Luna ya alta al este). Previsión: portavoz de AEMET vía La Voz del Sur 16/12/2026:
       'tiempo estable en gran parte de España'; puede llover en el extremo norte (otro medio dice que no): se dice 'gran parte', no 'toda'.
  5702 EXPLORAR · ELIGE UN REGALO (sorteo de Nochebuena, juego sin más).
  5703 EXPLOTAR · MENTALISMO: n − suma de cifras = múltiplo de 9; todos los múltiplos de 9 de la tabla son calcetines (assert).
  5704 EXPLORAR · TRABALENGUAS POR NIVELES (tradicionales) y 'di Pamplona' con un polvorón en la boca."""
import math, sys, random
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K
from core import W, H, WHITE, INK, clamp, lerp, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, vgrad, stars, snow
from dia_20261208 import ring
from dia_20261211 import country_shape
from dia_20261215 import town, moon_disc, night
from dia_20261217 import pop
from dia_20261218 import mix, bar, vortex
OUT = "/home/claude/tiktok/outdaily"; SR = K.SR
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB18CFF; PINK = 0xFFFF7AB8
RR = lambda x, y, w, h, r: skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
spoken = lambda P, t: (lambda s: s["speech"][1] - s["a"])(K.seg_at(P, t))


# ============================ 5701 LA CITA DE NOCHEBUENA
def balcony(c, x0, w, em, t, i, wall, look=0.0):
    """media pantalla: fachada con ventanas, persona asomada y barandilla."""
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x0, 0, w, H))
    rect(c, x0, 1240, w, H, wall); rect(c, x0, 1240, w, 18, with_alpha(WHITE, .35))
    gx = x0 + w / 2; rect(c, gx - 165, 1290, 330, 420, 0xFFFFC870, 16); K.glow(c, gx, 1480, 330, 0xFFFFC870, .35)
    K.emoji(c, em, gx, 1470 + 7 * math.sin(t * 2.2 + i), 290, rot=look + 3 * math.sin(t * 1.6 + i))
    rect(c, gx - 225, 1610, 450, 22, 0xFF10131F, 8)
    for k in range(10): rect(c, gx - 215 + k * 46, 1620, 12, 150, 0xFF10131F, 4)
    rect(c, gx - 225, 1760, 450, 18, 0xFF10131F, 8)
    for k in range(6):
        col = (RED, GOLD, GREEN, CYAN)[(k + i) % 4]; y = 1634 + 16 * math.sin(k * 1.6); K.glow(c, gx - 200 + k * 80, y, 30, col, .5 + .5 * math.sin(t * 4 + k * 2)); c.drawCircle(gx - 200 + k * 80, y, 10, fill(col))
    c.restore()


CA, CB = ["MADRID", "BILBAO", "VIGO", "MURCIA"], ["SEVILLA", "GIRONA", "PALMA", "CÁDIZ"]


def s_cita(c, t, P, V):
    sid, lt, d = seg(P, t); night(c, t); mid = W / 2
    if sid in ("h", "s1"):
        moon_disc(c, mid, 1000 - (10 * lt if sid == "h" else 0) + 6 * math.sin(t), 235 if sid == "h" else 190 + 6 * math.sin(t * 2))
        lk = 8 if sid == "s1" else 0
        balcony(c, 0, mid, "👵", t, 0, 0xFF5B2B3C, lk); balcony(c, mid, mid, "👦", t, 1, 0xFF22446B, -lk); rect(c, mid - 5, 1240, 10, H, WHITE)
        snow(c, t, 60, 9, .6)
        if sid == "h": bar(c, "24 DIC · 21:00", 1240, 92, 0xFFB3121F, WHITE, clamp(t / .01 + .99))
        else:
            for j, L in enumerate((CA, CB)):
                q = (lt / .75) % len(L); n = L[int(q)]; yy = 1845 + 40 * (1 - K.ease_back(clamp((q % 1) / .3), 1.6)); rect(c, 60 + j * 520, 1795, 440, 80, WHITE, 24); draw_text(c, n, 280 + j * 520, yy + 10, 56, INK, shadow=False)
            for j in (0, 1):
                for i in range(4):
                    q = (t * .9 + i / 4) % 1; x = lerp(270 + 540 * j, mid, q); y = lerp(1340, 1060, q); c.drawCircle(x, y, 9, fill(with_alpha(GOLD, math.sin(math.pi * q))))
        return
    if sid == "s2":
        k = ease_io(clamp(lt / (d * .7))); moon_disc(c, mid, 1150, 240 + 150 * k); town(c, t, 1760)
        rg = stroke(with_alpha(GOLD, .8), 7); c.drawCircle(mid, 1150, 440 + 14 * math.sin(t * 5), rg)
        bar(c, "LA MÁS GRANDE DE 2026", 1690, 74, GOLD, INK, clamp((lt - d * .35) / .3)); return
    if sid == "s3":
        moon_disc(c, 850, 830, 95); w, h = country_shape(c, "ESP_PEN", mid, 1230, 900, 700, 0xFF2C7A52, K.ease_back(clamp(lt / .4), 1.3), outline=0xFF8BE8B8)
        for i, (x, y) in enumerate(((430, 1250), (640, 1180), (560, 1420), (760, 1290), (380, 1450))):
            kk = K.ease_back(clamp((lt - .5 - .16 * i) / .3), 1.7)
            if kk > 0: K.glow(c, x, y, 90, GOLD, .5 * kk); K.emoji(c, "🌕", x, y, 105 * kk)
        for i, x in enumerate((250, 400, 560)):
            kk = clamp((lt - 1.3) / .4); K.emoji(c, "🌧", x + 10 * math.sin(t * 1.5 + i), 985, 96 * kk)
        bar(c, "PREVISIÓN A DÍA DE HOY", 1690, 60, WHITE, INK, clamp((lt - .9) / .3)); return
    if sid == "s4":
        moon_disc(c, 850, 860, 90); rect(c, 130, 960, 820, 830, 0xFF0B0D14, 70); rect(c, 152, 982, 776, 786, 0xFFE7DED2, 54); rect(c, 152, 982, 776, 120, 0xFF1F6F5C, 54); rect(c, 152, 1050, 776, 52, 0xFF1F6F5C)
        K.emoji(c, "❤", 230, 1044, 70); draw_text(c, "TÚ SABES QUIÉN", 560, 1064, 56, WHITE, shadow=False)
        if pop(c, 590, 1230, (lt - .35) / .3): rect(c, -300, -75, 600, 150, 0xFFD6F5C0, 34); draw_text(c, "El 24, a las 9 🌕"[:-2], 0, 20, 70, INK, shadow=False); K.emoji(c, "🌕", 262, -62, 90); c.restore()
        if pop(c, 590, 1410, (lt - d * .42) / .3): rect(c, -300, -75, 600, 150, 0xFFD6F5C0, 34); draw_text(c, "Mira la Luna", 0, 22, 70, INK, shadow=False); c.restore()
        if lt > d * .68:
            if pop(c, 400, 1600, (lt - d * .68) / .25): rect(c, -190, -75, 380, 150, WHITE, 34); [c.drawCircle(-70 + 70 * i, 10 * math.sin(t * 9 + i), 17, fill(0xFF8A8F98)) for i in range(3)]; c.restore()
        return
    moon_disc(c, mid, 880, 150 + 6 * math.sin(t * 3)); town(c, t, 1760)
    K.emoji(c, "👵", 190, 900 + 10 * math.sin(t * 3), 200, rot=8); K.emoji(c, "👦", 890, 900 + 10 * math.sin(t * 3 + 1), 200, rot=-8)


# península y Baleares: se recorta la silueta de España sin Canarias ni Ceuta/Melilla
import dia_20261211 as D11
_r0 = D11._rings
def _rings(code):
    if code != "ESP_PEN": return _r0(code)
    return [r for r in _r0("ESP") if min(p[1] for p in r) > 35.9]
D11._rings = _rings

V5701 = dict(slug="5701_cita_nochebuena_luna", accent=GOLD, drone=0.02, scene=s_cita, mood="luz", music=0.05, voices=K.VOICES, send="Y ESCRIBE: A LAS 9", rehook=None,
             sfx=[("h", .1, "bell", .14), ("s4", .35, "bubble", .25), ("s4", 1.6, "bubble", .25)], segs=[
    dict(id="h", who="nar", say="El veinticuatro a las nueve de la noche, haz esto con alguien que tengas lejos.", cap="Con quien tengas *LEJOS*", hold=.1),
    dict(id="s1", who="nar", cut=True, say="Salid los dos a la ventana, cada uno en su ciudad, y mirad hacia el este.", cap="Los dos, *A LA VEZ*", hold=.3),
    dict(id="s2", who="nar", cut=True, say="Veréis la misma luna. Estará llena, y es la más grande de todo el año.", cap="La *MISMA LUNA*", hold=.3),
    dict(id="s3", who="nar", cut=True, say="Y de momento hay suerte: la previsión da tiempo estable en gran parte de España.", cap="Y el tiempo *ACOMPAÑA*", hold=.3),
    dict(id="s4", who="nar", cut=True, say="Pero esto solo funciona si la otra persona lo sabe. Así que díselo hoy.", cap="Díselo *HOY*", hold=.4),
    dict(id="cta", who="nar", cut=True, say="Mándaselo, y escríbele solo: a las nueve. Sígueme, y el veintitrés te digo a qué hora sale en tu ciudad.", cap="Mándaselo a *ESA PERSONA*"),
])


def ov_cita(c, t, P):
    sid, lt, d = seg(P, t)
    if sid == "s3" and lt > .5: K.tag(c, W / 2, 1850, "AEMET, VÍA LA VOZ DEL SUR · 16/12/2026", lt - .5, accent=WHITE, size=30)
    if sid == "s2" and lt > .8: K.tag(c, W / 2, 1850, "EN CANARIAS, A LAS 20:00", lt - .8, accent=WHITE, size=32)


# ============================ 5702 ELIGE UN REGALO
G2 = [(0xFFE0263A, 0xFFFFD76A), (0xFF1F8A4C, 0xFFFFF1D0), (0xFF2463D8, 0xFFFFD76A), (0xFF8B3FD6, 0xFFFFE3F2), (0xFFF08A1D, 0xFFFFFFFF), (0xFF15A3A3, 0xFFFFD76A)]
RES = {3: ("🧽", "TE TOCA FREGAR"), 5: ("🧔", "CON EL CUÑADO"), 1: ("🦐", "LA ÚLTIMA GAMBA"), 6: ("🧒", "MESA DE LOS NIÑOS"), 4: ("😴", "TE DUERMES"), 2: ("👑", "¡TE LIBRAS!")}
ORDER = ["r3", "r5", "r1", "r6", "r4", "r2"]
MINI = {3: "FREGAR", 5: "CUÑADO", 1: "GAMBA", 6: "NIÑOS", 4: "ZZZ", 2: "LIBRE"}


def gift(c, x, y, s, n, t, lid=0.0, wob=0.0):
    """v60: caja de regalo numerada; lid 0–1 = la tapa sale volando."""
    b, r = G2[n - 1]; c.save(); c.translate(x, y); c.scale(s, s); c.rotate(wob)
    rect(c, -150, -70, 300, 210, b, 16); rect(c, -150, -70, 300, 34, 0x33000000); rect(c, -24, -70, 48, 210, r)
    c.save(); c.translate(140 * lid, -260 * lid); c.rotate(70 * lid); a = 1 - clamp(lid * 1.2 - .2); c.saveLayerAlpha(None, int(255 * a))
    rect(c, -168, -122, 336, 64, mix(b, WHITE, .14), 14); rect(c, -24, -122, 48, 64, r)
    for sg in (-1, 1):
        p = skia.Path(); p.moveTo(0, -120); p.cubicTo(sg * 40, -215, sg * 130, -190, 0, -120); c.drawPath(p, fill(r)); c.drawPath(p, stroke(0x44000000, 5))
    c.restore(); c.restore()
    c.drawCircle(0, 36, 70, fill(WHITE)); draw_text(c, str(n), 0, 73, 108, b, shadow=False); c.restore()


def gift_grid(c, t, done=(), dim=0.0):
    for i in range(6):
        n = i + 1; x = 285 + (i % 2) * 510; y = 890 + (i // 2) * 330
        if n in done:
            rect(c, x - 225, y - 135, 450, 290, 0xCC0A1226, 30); K.emoji(c, RES[n][0], x, y - 30, 150); draw_text(c, f"{n} · {MINI[n]}", x, y + 125, 46, GOLD, shadow=False)
        else: gift(c, x, y + 4 * math.sin(t * 3 + i), .98, n, t, 0, 4 * math.sin(t * 9 + i * 1.3) * (1 if (t * 1.2 + i * .37) % 2 < .6 else .15))
    if dim: c.drawRect(skia.Rect.MakeWH(W, H), fill(with_alpha(0xFF050A18, dim)))


def s_reg(c, t, P, V):
    sid, lt, d = seg(P, t); vgrad(c, 0xFF7A1226, 0xFF1E0610); snow(c, t, 80, 4, .5)
    if sid == "h":
        gift_grid(c, t); sp = spoken(P, t)
        if lt > sp: left = clamp((d - lt) / (d - sp)); rect(c, 190, 1740, 700, 34, 0x55FFFFFF, 17); rect(c, 190, 1740, 700 * left, 34, GOLD if left > .35 else RED, 17)
        return
    if sid in ORDER:
        j = ORDER.index(sid); n = int(sid[1]); done = [int(o[1]) for o in ORDER[:j]]; win = n == 2
        gift_grid(c, t, done, .80 * clamp(lt / .2 + .3)); col = G2[n - 1][0]
        for i in range(14):
            a = i * math.pi / 7 + t * .5; p = skia.Path(); p.moveTo(W / 2, 1180); p.lineTo(W / 2 + 1400 * math.cos(a), 1180 + 1400 * math.sin(a)); p.lineTo(W / 2 + 1400 * math.cos(a + .2), 1180 + 1400 * math.sin(a + .2)); p.close(); c.drawPath(p, fill(with_alpha(GOLD if win else col, .25)))
        op = clamp((lt - .55) / .35); gift(c, W / 2, 1480, 1.35, n, t, op, 7 * math.sin(t * 34) * (1 - op) * clamp(lt / .2))
        if op > 0:
            s = K.ease_back(clamp((lt - .6) / .35), 1.8); K.glow(c, W / 2, 1030, 420, GOLD, .6 * op); K.emoji(c, RES[n][0], W / 2, 1290 - 260 * s + 12 * math.sin(t * 5), 420 * s, rot=7 * math.sin(t * 4))
            q = random.Random(n)
            for i in range(34):
                a = q.uniform(-2.8, -.35); v = q.uniform(500, 1300); u = lt - .6; x = W / 2 + v * math.cos(a) * u; y = 1380 + v * math.sin(a) * u + 900 * u * u
                if u > 0: c.save(); c.translate(x, y); c.rotate(t * 300 + i * 40); rect(c, -11, -7, 22, 14, (RED, GOLD, GREEN, CYAN, PINK)[i % 5]); c.restore()
            bar(c, RES[n][1], 1770, 78 if len(RES[n][1]) < 16 else 66, GOLD if win else WHITE, INK, clamp((lt - .75) / .3))
        return
    for i, n in enumerate((2, 3)): K.emoji(c, RES[n][0], 250 + i * 580, 900 + 18 * math.sin(t * 5 + i), 260, rot=8 * math.sin(t * 4 + i))
    gift(c, W / 2, 900, .8, 2, t, 0, 5 * math.sin(t * 8))


V5702 = dict(slug="5702_elige_un_regalo", accent=GOLD, drone=0.0, scene=s_reg, mood="luz", music=0.06, voices=K.VOICES, send="AL GRUPO DE LA FAMILIA", rehook=None,
             sfx=[("h", f"e{x}", "tick", .2) for x in (.1, .7, 1.3, 1.9)] + [(o, .58, "bubble", .3) for o in ORDER[:-1]] + [("r2", .58, "bell", .25)], segs=[
    dict(id="h", who="nar", say="Solo uno de estos regalos te libra de fregar en Nochebuena. ¡Elige uno!", cap="Elige *UN REGALO*", hold=2.3),
    dict(id="r3", who="nar", cut=True, say="Si tienes el tres, te toca fregar. Lo siento.", cap="El *3*", hold=.3),
    dict(id="r5", who="nar", cut=True, say="Con el cinco, te sientan al lado del cuñado.", cap="El *5*", hold=.3),
    dict(id="r1", who="nar", cut=True, say="Con el uno, te quedas con la última gamba.", cap="El *1*", hold=.3),
    dict(id="r6", who="nar", cut=True, say="El seis cena en la mesa de los niños, aunque tenga cuarenta años.", cap="El *6*", hold=.2),
    dict(id="r4", who="nar", cut=True, say="El cuatro se duerme en el sofá antes del postre.", cap="El *4*", hold=.2),
    dict(id="r2", who="nar", cut=True, say="Y el que eligió el dos, no friega ni un plato.", cap="¡El *2* GANA!", hold=.7),
    dict(id="cta", who="nar", cut=True, say="Mándalo al grupo de la familia, y que cada uno diga su número. ¿Qué te ha tocado a ti?", cap="¿Qué número | *TE HA TOCADO*?"),
])

# ============================ 5703 TE ADIVINO EL REGALO
SOCK = "🧦"; DEC = ["📱", "🎮", "⌚", "📚", "🧣", "👟", "🎧", "🧸", "🍫", "🎸", "🚲", "⚽", "💍", "👜", "🎨", "📷", "🧤", "🎲", "☕", "🌵"]
_q = random.Random(1912); TABLE = {}
for n in range(1, 89):
    ban = {TABLE.get(n - 1), TABLE.get(n - 8)}; TABLE[n] = SOCK if n % 9 == 0 else _q.choice([e for e in DEC if e not in ban])
assert all(TABLE[n - sum(map(int, str(n)))] == SOCK for n in range(10, 100)) and sum(v == SOCK for v in TABLE.values()) == 9


def psychic_table(c, t, y0=735, hot=False):
    """v60: 8×11 con número + emoji; todos los múltiplos de 9 llevan el mismo (con 8 columnas no se alinean en vertical)."""
    cw, ch = 130, 92; rect(c, 14, y0 - 12, W - 28, ch * 11 + 24, 0xF0120826, 28)
    for n in range(1, 89):
        i = n - 1; x = 20 + (i % 8) * cw; y = y0 + (i // 8) * ch; tw = 0.0
        rect(c, x + 3, y + 3, cw - 6, ch - 6, 0xFF2E1A58 if (i % 8 + i // 8) % 2 else 0xFF3A226C, 14)
        draw_text(c, str(n), x + 33, y + 58, 40, GOLD, shadow=False); K.emoji(c, TABLE[n], x + 90, y + 46 + 2 * math.sin(t * 4 + n), 62)


def opbox(c, t, lt, big, sub, ex, k2):
    s = K.ease_back(clamp(lt / .35), 1.8) * (1 + .02 * math.sin(t * 6)); K.glow(c, W / 2, 1040, 430, GOLD, .4); c.save(); c.translate(W / 2, 1040); c.scale(s, s); rect(c, -430, -190, 860, 380, 0xF0140A2E, 64); c.drawRRect(RR(-430, -190, 860, 380, 64), stroke(GOLD, 10)); draw_text(c, big, 0, 30, 150, GOLD, shadow=False); draw_text(c, sub, 0, 130, 60, WHITE, shadow=False); c.restore()
    if pop(c, W / 2, 1400, k2): rect(c, -380, -80, 760, 160, WHITE, 40); draw_text(c, ex, 0, 26, 78, INK, shadow=False); c.restore()


def tbar(c, lt, d, sp, y, col):
    left = clamp((d - lt) / max(.1, d - sp)) if lt > sp else 1; rect(c, 190, y, 700, 30, 0x44FFFFFF, 15); rect(c, 190, y, 700 * left, 30, col, 15)


def s_mag(c, t, P, V):
    sid, lt, d = seg(P, t); vgrad(c, 0xFF2A0F55, 0xFF07020F); vortex(c, t); sp = spoken(P, t)
    if sid == "h":
        K.glow(c, W / 2, 1200, 520, GOLD, .6); gift(c, W / 2, 1180, 2.1, 1, t, 0, 4 * math.sin(t * 22) * (.4 + .6 * (math.sin(t * 3) > 0))); rect(c, W / 2 - 170, 1098, 340, 322, G2[0][0], 20); draw_text(c, "?", W / 2, 1400, 320, WHITE, shadow=False)
        bar(c, "DEL 10 AL 99", 1620, 92, GOLD, INK); return
    if sid == "s1": opbox(c, t, lt, "? + ?", "SUMA SUS DOS CIFRAS", "47  →  4 + 7 = 11", (lt - .5) / .3); tbar(c, lt, d, sp, 1580, GOLD); return
    if sid == "s2": opbox(c, t, lt, "RESTA", "ESO A TU NÚMERO", "47 − 11 = …", (lt - .5) / .3); tbar(c, lt, d, sp, 1580, CYAN); return
    if sid == "s3": psychic_table(c, t); tbar(c, lt, d, sp, 1785, GREEN); return
    if sid == "s4":
        K.glow(c, W / 2, 1180, 560, PURP, .8); c.drawCircle(W / 2, 1160, 330, fill(0xFF3B1C80)); c.drawCircle(W / 2, 1160, 330, stroke(0xFFC9A6FF, 10)); c.save(); p = skia.Path(); p.addCircle(W / 2, 1160, 322); c.clipPath(p, True)
        for i in range(7): K.glow(c, W / 2 + 190 * math.sin(t * 1.1 + i * 2), 1160 + 170 * math.cos(t * 1.4 + i), 170, (PINK, CYAN, PURP)[i % 3], .5)
        k = clamp(lt / d)
        for i in (-1, 1): c.saveLayerAlpha(None, int(150 * k)); K.emoji(c, SOCK, W / 2 + 85 * i, 1170 + 14 * math.sin(t * 4 + i), 190, rot=14 * i); c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=0xCC1A0A40, BlendMode=skia.BlendMode.kSrcATop)); c.restore()
        c.restore(); c.drawOval(skia.Rect(W / 2 - 170, 910, W / 2 - 20, 990), fill(0x55FFFFFF)); rect(c, W / 2 - 220, 1470, 440, 110, 0xFFC98A1E, 30); return
    if sid == "s5":
        K.glow(c, W / 2, 1180, 600, GOLD, .7); q = random.Random(4)
        for i in range(26):
            x = q.uniform(0, W); y = (q.uniform(0, 1900) + t * q.uniform(250, 520)) % 1400 + 680; K.emoji(c, SOCK, x, y, q.uniform(80, 130), alpha=.75, rot=t * 60 + i * 30)
        s = K.ease_back(clamp(lt / .35), 1.9); K.emoji(c, SOCK, W / 2, 1180, 620 * s, rot=8 * math.sin(t * 6)); bar(c, "OTRO AÑO MÁS", 1660, 92, RED, WHITE, clamp((lt - .9) / .3)); return
    for i in range(3): K.emoji(c, SOCK, 220 + i * 320, 880 + 30 * abs(math.sin(t * 5 + i)), 230, rot=14 * math.sin(t * 4 + i))


V5703 = dict(slug="5703_te_adivino_el_regalo", accent=GOLD, drone=0.03, scene=s_mag, mood="misterio", music=0.05, voices=K.VOICES, send="A QUIEN REGALA CALCETINES", rehook=None,
             sfx=[("s5", .05, "bell", .16)] + [(s, f"e{x}", "tick", .12) for s in ("s1", "s2", "s3") for x in (.2, .9, 1.6, 2.3)], segs=[
    dict(id="h", who="nar", say="Piensa un número de dos cifras, y te digo qué te van a regalar.", cap="Te adivino *EL REGALO*", hold=.4),
    dict(id="s1", who="nar", cut=True, say="Suma sus dos cifras, la primera más la segunda.", cap="*SUMA* las dos", hold=1.8),
    dict(id="s2", who="nar", cut=True, say="Y ahora, resta esa suma a tu número.", cap="Ahora *RESTA*", hold=2.6),
    dict(id="s3", who="nar", cut=True, say="Busca tu resultado en la tabla, y mira qué regalo tiene al lado.", cap="Busca *TU NÚMERO*", hold=3.0),
    dict(id="s4", who="nar", cut=True, say="No me lo digas. Veo dos cosas iguales, y muy calentitas.", cap="Lo estoy *VIENDO*…", hold=.5),
    dict(id="s5", who="nar", cut=True, say="¡Son unos calcetines! Otra vez calcetines, como todos los años.", cap="¡*CALCETINES*!", hold=.6),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien siempre regala calcetines, y que te diga solo su regalo. ¿He acertado el tuyo?", cap="¿*HE ACERTADO*?"),
])

# ============================ 5704 TRABALENGUAS POR NIVELES
TW = {"h": (["TRES TRISTES", "TIGRES TRAGABAN", "TRIGO EN", "UN TRIGAL"], 3.3, "🐯", (0xFF1E6B4A, 0xFF06241A), GREEN),
      "n2": (["PABLITO CLAVÓ", "UN CLAVITO EN", "LA CALVA DE", "UN CALVITO"], 3.2, "🔨", (0xFF1C4F9C, 0xFF061536), CYAN),
      "n3": (["EL CIELO ESTÁ", "ENLADRILLADO,", "¿QUIÉN LO", "DESENLADRILLARÁ?"], 3.4, "🧱", (0xFF8A3A16, 0xFF2A0E04), 0xFFFF9A4A)}


def karaoke(c, t, u, lines, dur, col, y0=860, size=104):
    """v60: el espectador lee en voz alta: cada palabra se enciende a ritmo (proporcional a sus letras)."""
    ws = [(i, w) for i, l in enumerate(lines) for w in l.split()]; tot = sum(len(w) + 1.5 for _, w in ws); acc = 0; f = K.font(size, K.TF_XBOLD)
    rect(c, 40, y0 - 130, W - 80, len(lines) * 135 + 60, 0xDD05070F, 44); st_ = {}
    for j, (i, w) in enumerate(ws): st_[j] = (acc / tot * dur, (acc + len(w) + 1.5) / tot * dur); acc += len(w) + 1.5
    j = 0
    for i, l in enumerate(lines):
        ff = f; wl = K.text_w(l, f); sc = min(1, (W - 130) / wl); ff = K.font(size * sc, K.TF_XBOLD); x = W / 2 - K.text_w(l, ff) / 2
        for w in l.split():
            a, b = st_[j]; on = a <= u < b; past = u >= b; ww = K.text_w(w, ff); yy = y0 + i * 135 - (10 if on else 0)
            if on: rect(c, x - 14, yy - size * sc * .86, ww + 28, size * sc * 1.12, col, 18)
            c.drawString(w, x, yy, ff, fill(INK if on else (col if past else WHITE))); x += ww + K.text_w(" ", ff); j += 1


def metronome(V):
    def extra(m, P):
        for s in P["segs"]:
            if s["id"] in TW:
                du = TW[s["id"]][1]; n = {"h": 10, "n2": 12, "n3": 14}[s["id"]]
                for k in range(n):
                    w = K._sfx_wave("tick") * (.30 if k % 2 == 0 else .16); i = int((s["speech"][1] + .15 + k * du / n) * SR); m.buf[i:i + len(w)] += w
    return extra


def polvoron(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s); c.drawOval(skia.Rect(-190, 20, 190, 120), fill(0xFFB98A4C)); rect(c, -190, -60, 380, 130, 0xFFD9A862); c.drawOval(skia.Rect(-190, -120, 190, 0), fill(0xFFF0CF93)); q = random.Random(6)
    for _ in range(46): a = q.uniform(0, 6.28); r = q.uniform(0, 1) ** .5; c.drawCircle(175 * r * math.cos(a), -60 + 52 * r * math.sin(a), q.uniform(6, 17), fill(with_alpha(WHITE, .85)))
    c.restore()


def s_trab(c, t, P, V):
    sid, lt, d = seg(P, t); sp = spoken(P, t)
    if sid in TW:
        L, du, em, bg, col = TW[sid]; vgrad(c, *bg); u = lt - sp - .15
        for i in range(12):
            q = random.Random(i + len(sid)); K.emoji(c, em, (q.uniform(0, W) + t * 40) % (W + 160) - 80, 700 + i * 100 + 14 * math.sin(t * 3 + i), 110, alpha=.22, rot=20 * math.sin(t * 2 + i))
        karaoke(c, t, u if lt > sp else -1, L, du, col)
        for i in range(3): K.emoji(c, em, 270 + i * 270, 1560 - 60 * abs(math.sin(t * 5 + i * .8)), 220, rot=10 * math.sin(t * 6 + i))
        n = {"h": 1, "n2": 2, "n3": 3}[sid]
        if u > 0: rect(c, 90, 1740, 900, 36, 0x55FFFFFF, 18); rect(c, 90, 1740, 900 * clamp(u / du), 36, col, 18)
        else: bar(c, "LÉELO EN VOZ ALTA", 1750, 64, col, INK)
        return
    if sid == "n4":
        vgrad(c, 0xFF6A1030, 0xFF1A0410); u = lt - sp; K.glow(c, W / 2, 1200, 560, PINK, .5); polvoron(c, W / 2 + 250, 850 + 10 * math.sin(t * 4), .85, t) if u < 0 else None
        go = clamp(u / .25); K.emoji(c, "😐" if u < 0 else "😮", W / 2 - (110 if u < 0 else 0), 1080 + (8 * math.sin(t * 40) if u > 0 else 0), 480)
        if u > 0:
            q = random.Random(9)
            for i in range(90):
                a = q.uniform(-.4, 3.5); v = q.uniform(200, 900); b = q.uniform(0, 1.2); uu = (u - b) % 1.3
                if u > b: c.drawCircle(W / 2 + v * math.cos(a) * uu, 1170 + v * .5 * math.sin(a) * uu + 520 * uu * uu, q.uniform(6, 20), fill(with_alpha(q.choice([0xFFF0CF93, WHITE, 0xFFD9A862]), clamp(1.25 - uu))))
        s = 1 + .05 * math.sin(t * 8); c.save(); c.translate(W / 2, 1530); c.scale(s, s); c.rotate(3 * math.sin(t * 25) if u > 0 else 0); rect(c, -440, -120, 880, 200, GOLD, 44); draw_text(c, "DI «PAMPLONA»" if u < 0 else "¡PFFFAMPLONA!", 0, 18, 104, INK, shadow=False); c.restore(); return
    vgrad(c, 0xFF6A1030, 0xFF1A0410)
    for i, e in enumerate("🐯🔨🧱"): K.emoji(c, e, 220 + i * 320, 880 + 30 * abs(math.sin(t * 5 + i)), 220, rot=12 * math.sin(t * 4 + i))


V5704 = dict(slug="5704_trabalenguas_polvoron", accent=GOLD, drone=0.0, scene=s_trab, mood="luz", music=0.035, voices=K.VOICES, send="A QUIEN SE TRABA SIEMPRE", rehook=None,
             sfx=[("n4", "e0.05", "bubble", .4), ("n4", "e0.45", "bubble", .3), ("n4", "e0.9", "bubble", .3)], segs=[
    dict(id="h", who="nar", say="¿A que no dices esto en voz alta sin trabarte?", cap="¿A que *TE TRABAS*?", hold=3.6),
    dict(id="n2", who="nar", cut=True, say="Muy bien, ese era fácil. Vamos con el segundo.", cap="Nivel *2*", hold=3.5),
    dict(id="n3", who="nar", cut=True, say="Ahora el tercero, que ya es más serio.", cap="Nivel *3*", hold=3.7),
    dict(id="n4", who="nar", cut=True, say="Y el nivel final: di Pamplona, con un polvorón en la boca.", cap="Nivel *FINAL*", hold=2.0),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien más se trabe de tu familia, y grabadlo juntos. ¿A qué nivel has llegado tú?", cap="¿Hasta qué nivel | *HAS LLEGADO*?"),
])
no = lambda c, t, P: None
VIDEOS = {"5701": V5701, "5702": V5702, "5703": V5703, "5704": V5704}
OVS = {"5701": ov_cita}
EXTRA = {"5704": metronome}
def make_scene(k, V):
    def scene(c, t, P):
        V["scene"](c, t, P, V); OVS.get(k, no)(c, t, P)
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
        V = VIDEOS[k]; K.run(V, make_scene(k, V), OUT, preview=pv, extra_audio=EXTRA[k](V) if k in EXTRA else None)
