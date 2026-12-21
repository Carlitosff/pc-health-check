"""Producción 21/12/2026 — RETO 10.000, día 22 (lunes). Todo 2D salvo la ciudad. Voz: core.VOICES (supertonicR:5); Hugging Face sigue con 403 (21/12).
LECTURA 20/12: +21 seguidores (418 → 439), RÉCORD del reto. TU CUMPLEAÑOS EN LA CALCULADORA = 3.605 vistas (récord), 2.473 de alcance, 12 envíos y 16 guardados;
  la CIUDAD del tren subió a 1.476 de alcance (de 203) con 6 comentarios. 'Tu primera llamada' (Gordo) se quedó en 435: la lotería sigue sin funcionar aquí.
MEZCLA: EXPLOTAR = truco con respuesta PROPIA que necesita a otra persona (calculadora 4,9/1k, animal 8,1/1k). EXPLORAR = POV nostálgico y '¿qué harías?'.
MEJORA DEL DÍA (motor v62): `magic_card()` (tarjeta binaria con assert), `ab_cards()` (dilema A/B con cuenta atrás) y TRAIN.full en la ciudad (tren lleno).
  5901 EXPLOTAR · CALCULADORA: (h·2+3)·50 + edad − 150 = 100h + edad (assert h 0–9, edad 10–99).
  5902 EXPLORAR · POV NOSTÁLGICO: la mesa de los niños en Nochebuena (sin datos).
  5903 EXPLOTAR · TARJETAS MÁGICAS 1–31 (bits; assert de las 31 sumas).
  5904 EXPLORAR · ¿QUÉ HARÍAS EN NOCHEBUENA? 4 dilemas A/B, comenta tus 4 letras."""
import math, sys, random
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K
from core import W, H, WHITE, INK, clamp, lerp, with_alpha, fill, stroke, draw_text
from dia_20261204 import seg, ease_io, rect, vgrad
from dia_20261208 import ring
from dia_20261217 import pop
from dia_20261218 import mix, bar, vortex
from dia_20261220 import rays, confetti, calc, pointer
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB18CFF; PINK = 0xFFFF7AB8
RR = lambda x, y, w, h, r: skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
def spoken(P, t): s = K.seg_at(P, t); return s["speech"][1] - s["a"]


# ============================ 5901 TU EDAD EN LA CALCULADORA
assert all(((h * 2 + 3) * 50 + e) - 150 == h * 100 + e for h in range(10) for e in range(10, 100))
assert [2 * 2, 2 * 2 + 3, (2 * 2 + 3) * 50, (2 * 2 + 3) * 50 + 34, (2 * 2 + 3) * 50 + 34 - 150] == [4, 7, 350, 384, 234]
STEP = {"s1": ("2×2=", 4, "HERMANOS × 2", "0"), "s2": ("+3=", 7, "+ 3", "4"), "s3": ("×50=", 350, "× 50", "7"), "s4": ("+34=", 384, "+ TU EDAD", "350"), "s5": ("−150=", 234, "− 150", "384")}


def s_edad(c, t, P, V):
    sid, lt, d = seg(P, t); sp = spoken(P, t); vgrad(c, 0xFF0E4A3C, 0xFF04161A); vortex(c, t, GREEN)
    if sid == "h":
        q = random.Random(int(t * 14)); calc(c, W / 2, 1270, 1.05, t, f"{q.randint(18, 79)} AÑOS"[:8], q.choice(["1", "5", "9", "×", "="]), 1.0, .5)
        for i, e in enumerate("🎂🤫👵🧔"): K.emoji(c, e, (90, 990, 90, 990)[i], (900, 1010, 1560, 1650)[i] + 24 * math.sin(t * 3 + i), 170, rot=12 * math.sin(t * 4 + i))
        return
    if sid in STEP:
        seq, res, big, prevv = STEP[sid]
        if pop(c, W / 2, 840, .35 + lt / .3): s = 1 + .03 * math.sin(t * 7); c.scale(s, s); rect(c, -470, -115, 940, 210, GOLD, 50); draw_text(c, big, 0, 42, 124, INK, shadow=False); c.restore()
        t0 = .5; per = .3; j = int((lt - t0) / per) if lt >= t0 else -1; hk = 0; hot = None; disp = prevv
        if j >= 0:
            jj = min(j, len(seq) - 1); hot = seq[jj]; hk = clamp(1 - (lt - t0 - jj * per) / .26); body = seq[:jj + 1]; disp = str(res) if body.endswith("=") else ((prevv if sid != "s1" else "") + body)
        calc(c, W / 2, 1370, .82, t, disp, hot, hk)
        draw_text(c, "EJEMPLO: 2 HERMANOS, 34 AÑOS", W / 2, 1822, 44, WHITE, outline=8)
        left = clamp((d - lt) / max(.1, d - sp)) if lt > sp else 1; rect(c, 190, 1850, 700, 26, 0x44FFFFFF, 13); rect(c, 190, 1850, 700 * left, 26, GREEN if left > .3 else RED, 13); return
    if sid == "s6":
        rays(c, t, 1180, GOLD, .22); K.glow(c, W / 2, 1180, 620, GOLD, .7); sp1 = ease_io(clamp((lt - .5) / .4)); kk = K.ease_back(clamp(lt / .3 + .2), 1.6)
        for txt, x, lab, col in (("2", W / 2 - 50 - 200 * sp1, "HERMANOS", CYAN), ("34", W / 2 + 90 + 140 * sp1, "AÑOS", GOLD)):
            c.save(); c.translate(x, 1130); c.scale(kk, kk); w = 250 + 110 * len(txt)
            if sp1 > .1: rect(c, -w / 2, -210, w, 400, with_alpha(0xFF0B1030, .95 * sp1), 50); c.drawRRect(RR(-w / 2, -210, w, 400, 50), stroke(with_alpha(col, sp1), 10)); draw_text(c, lab, 0, 150, 58, with_alpha(col, sp1), shadow=False)
            draw_text(c, txt, 0, 60, 250, WHITE, shadow=False); c.restore()
        confetti(c, lt - .4, 5, 70, 1200); bar(c, "PRIMERO HERMANOS, LUEGO EDAD", 1520, 58, WHITE, INK, clamp((lt - .9) / .3)); K.emoji(c, "🤫", W / 2, 1720 - 20 * abs(math.sin(t * 5)), 230); return
    for i, e in enumerate("🎂🤫🎂"): K.emoji(c, e, 220 + i * 320, 880 + 28 * abs(math.sin(t * 5 + i)), 220, rot=10 * math.sin(t * 4 + i))


V5901 = dict(slug="5901_tu_edad_en_la_calculadora", accent=GOLD, drone=0.02, scene=s_edad, mood="misterio", music=0.05, voices=K.VOICES, send="A QUIEN ESCONDE SU EDAD", rehook=None,
             sfx=[(s, .5 + .3 * i, "click", .28) for s, v in STEP.items() for i in range(len(v[0]))] + [("s6", .4, "bell", .18)], segs=[
    dict(id="h", who="nar", say="Abre la calculadora, y te digo cuántos años tienes.", cap="Sé *TU EDAD*", hold=.6),
    dict(id="s1", who="nar", cut=True, say="Pon cuántos hermanos tienes, y multiplícalo por dos.", cap="Tus *HERMANOS* por 2", hold=1.1),
    dict(id="s2", who="nar", cut=True, say="Al resultado le sumas tres, y pulsas igual.", cap="Súmale *3*", hold=1.0),
    dict(id="s3", who="nar", cut=True, say="Ahora lo multiplicas por cincuenta, y pulsas igual.", cap="Multiplica por *50*", hold=.9),
    dict(id="s4", who="nar", cut=True, say="Ahora le sumas los años que tienes, sin quitarte ninguno.", cap="Suma *TU EDAD*", hold=.9),
    dict(id="s5", who="nar", cut=True, say="Y para terminar, le restas ciento cincuenta.", cap="Resta *150*", hold=.9),
    dict(id="s6", who="nar", cut=True, say="Mira la pantalla: delante, tus hermanos, y al final, tu edad.", cap="¡Es *TU EDAD*!", hold=.5),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien nunca dice su edad, y pídele solo el número que le sale.", cap="¿Te ha *SALIDO*? | *SÍ* o *NO*"),
])

# ============================ 5902 POV: LA MESA DE LOS NIÑOS
def lights(c, t, y=740, n=12):
    for i in range(n):
        col = (RED, GOLD, GREEN, CYAN)[i % 4]; yy = y + 20 * math.sin(i * 1.3); K.glow(c, 45 + i * 90, yy, 36, col, .4 + .4 * math.sin(t * 4 + i * 2)); c.drawCircle(45 + i * 90, yy, 12, fill(col))


def kidtable(c, t, y=1450, cloth=0xFFE53950):
    rect(c, 170, y, 740, 40, cloth, 10); [rect(c, 170 + i * 92, y + 40, 46, 30, cloth, 0) for i in range(8)]
    for x in (230, 850): c.drawLine(x, y + 60, x - 40, y + 330, stroke(0xFF9AA3B5, 16)); c.drawLine(x, y + 60, x + 40, y + 330, stroke(0xFF9AA3B5, 16))


def s_mesa(c, t, P, V):
    sid, lt, d = seg(P, t); k = K.ease_back(clamp(lt / .35 + .3), 1.5)
    warm = (0xFF5A2A10, 0xFF180A04)
    if sid == "h":
        vgrad(c, *warm); lights(c, t); K.glow(c, W / 2, 1200, 640, GOLD, .45)
        rect(c, 0, 900, W, 160, 0xFF3A1A0A); K.emoji(c, "🍗", 220, 930, 120); K.emoji(c, "🍷", 420, 930, 110); K.emoji(c, "🥖", 640, 930, 120); K.emoji(c, "🧓", 860, 860, 150)
        kidtable(c, t, 1440)
        for i, e in enumerate("👧🧒👦"): K.emoji(c, e, 330 + i * 210, 1340 - 30 * abs(math.sin(t * 6 + i)), 220, rot=8 * math.sin(t * 5 + i))
        if pop(c, W / 2, 1120, clamp(t / .3)): rect(c, -330, -62, 660, 124, GOLD, 40); draw_text(c, "MESA DE LOS NIÑOS", 0, 22, 56, INK, shadow=False); c.restore()
        return
    if sid == "p1":
        vgrad(c, 0xFF1C4F9C, 0xFF061536); lights(c, t); kidtable(c, t, 1480, 0xFF2E7D4F)
        K.emoji(c, "🪑", 300, 1330 + 6 * math.sin(t * 8), 300 * k, rot=-8 + 4 * math.sin(t * 6)); K.emoji(c, "🪑", 780, 1330, 300 * k, rot=8)
        bar(c, "SILLA PLEGABLE + MESA DE TERRAZA", 1000, 50, WHITE, INK, clamp((lt - .3) / .3)); return
    if sid == "p2":
        vgrad(c, 0xFF8A2A6E, 0xFF260820); lights(c, t); kidtable(c, t, 1500)
        K.emoji(c, "👦", W / 2, 1300 - 20 * abs(math.sin(t * 4)), 380 * k); K.emoji(c, "👑", W / 2, 1060 - 20 * abs(math.sin(t * 4)), 170, rot=10 * math.sin(t * 3))
        for i, x in enumerate((170, 910)): K.emoji(c, "🙄", x, 1380, 160)
        bar(c, "EL PRIMO QUE MANDABA", 860, 60, GOLD, INK, clamp((lt - .3) / .3)); return
    if sid == "p3":
        vgrad(c, 0xFFA8481A, 0xFF2E0F04); lights(c, t); u = (t * .6) % 1
        rect(c, 120, 1100, 840, 40, 0xFFF3E6D0, 10); rect(c, 120, 1140, 840, 260, 0x66000000)
        for i, e in enumerate("🧒👧"): K.emoji(c, e, 330 + 380 * i + 60 * math.sin(t * 2 + i), 1300 + 10 * math.sin(t * 9 + i), 200)
        for i, e in enumerate("🦵🦵🦵🦵"): K.emoji(c, e, 210 + i * 210, 1520, 170)
        K.emoji(c, "🍬", 540, 1250 - 200 * math.sin(math.pi * u), 110, rot=t * 300)
        bar(c, "LA GUARIDA: DEBAJO DE LA MESA GRANDE", 900, 46, WHITE, INK, clamp((lt - .3) / .3)); return
    if sid == "p4":
        u = ease_io(clamp((lt - .4) / 1.2)); vgrad(c, mix(0xFF2A1A5E, 0xFF0A1440, u), 0xFF05061A)
        for i in range(30): q = random.Random(i); c.drawCircle(q.uniform(0, W), q.uniform(760, 1100), q.uniform(2, 5), fill(with_alpha(WHITE, .3 + .3 * math.sin(t * 3 + i))))
        K.emoji(c, "🛋", W / 2 - 260 * u, 1380, 520, alpha=1 - u); K.emoji(c, "🛏", W / 2 + 260 * (1 - u), 1400, 520, alpha=u)
        K.emoji(c, "😴", W / 2 + lerp(-260, 260, 0) * 0 + lerp(-120, 120, u), 1230 + 10 * math.sin(t * 2), 230)
        for i in range(3): q = (t * .5 + i / 3) % 1; draw_text(c, "z", W / 2 + 140 + 60 * q, 1110 - 220 * q, 60 + 60 * q, with_alpha(WHITE, 1 - q), shadow=False)
        bar(c, "¿CÓMO LLEGASTE A TU CAMA?", 900, 58, GOLD, INK, clamp((lt - .3) / .3)); return
    if sid == "s5":
        vgrad(c, *warm); lights(c, t); K.glow(c, W / 2, 1200, 700, GOLD, .7); rays(c, t, 1200, GOLD, .14)
        rect(c, 0, 1360, W, 50, 0xFFF3E6D0); u = ease_io(clamp((lt - .3) / 1.0))
        for i, e in enumerate("🧑👩🧔"): K.emoji(c, e, 300 + i * 240, 1230 + 8 * math.sin(t * 3 + i), 260)
        kidtable(c, t, 1600)
        for i, e in enumerate("👶🧒👧"): K.emoji(c, e, 330 + i * 210, 1530 - 20 * abs(math.sin(t * 6 + i)) + 300 * (1 - u), 170, alpha=u)
        bar(c, "AHORA LA MESA GRANDE ERES TÚ", 930, 56, WHITE, INK, clamp((lt - .5) / .3)); return
    vgrad(c, *warm); lights(c, t); kidtable(c, t, 1620)
    for i, e in enumerate("👧🧒👦"): K.emoji(c, e, 330 + i * 210, 900 - 30 * abs(math.sin(t * 6 + i)), 190, rot=8 * math.sin(t * 5 + i))


V5902 = dict(slug="5902_la_mesa_de_los_ninos", accent=GOLD, drone=0.0, scene=s_mesa, mood="luz", music=0.07, voices=K.VOICES, send="A TU PRIMO DE AQUELLA MESA", rehook=("p4", "Y LA MEJOR…"),
             sfx=[(s, .1, "bubble", .28) for s in ("p1", "p2", "p3", "p4")] + [("s5", .5, "bell", .16)], segs=[
    dict(id="h", who="nar", say="Si en Nochebuena te sentaban en la mesa de los niños, esto es para ti.", cap="La *MESA* de los niños", hold=.2),
    dict(id="p1", who="nar", cut=True, say="Las sillas eran plegables, y la mesa era la de la terraza con un mantel encima.", cap="Sillas *PLEGABLES*", hold=.3),
    dict(id="p2", who="nar", cut=True, say="Siempre había un primo mayor que se creía el jefe de todos.", cap="El primo *JEFE*", hold=.3),
    dict(id="p3", who="nar", cut=True, say="En cuanto nadie miraba, os metíais debajo de la mesa de los mayores.", cap="*DEBAJO* de la mesa", hold=.3),
    dict(id="p4", who="nar", cut=True, say="Y te quedabas dormido en el sofá, pero te despertabas en tu cama.", cap="Y te *DESPERTABAS*…", hold=.4),
    dict(id="s5", who="nar", cut=True, say="Ahora los que se sientan en la mesa grande sois vosotros. Y la pequeña la llenan vuestros hijos.", cap="Ahora sois *VOSOTROS*", hold=.6),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a tu primo de aquella mesa. Y comenta, ¿quién era el jefe?", cap="¿Quién era *EL JEFE*?"),
])

# ============================ 5903 TARJETAS MÁGICAS
CARDS = [[n for n in range(1, 32) if n & (1 << b)] for b in range(5)]
assert all(len(cd) == 16 and cd[0] == 1 << b for b, cd in enumerate(CARDS))
assert all(sum(cd[0] for cd in CARDS if n in cd) == n for n in range(1, 32))
EXN = 13; EXY = [EXN in cd for cd in CARDS]; assert EXY == [True, False, True, True, False]
CCOL = [CYAN, PINK, GOLD, GREEN, PURP]


def magic_card(c, x, y, s, b, t, rot=0.0, hi_first=0.0, mark=None, a=1.0):
    """v62: tarjeta mágica b (números con el bit b encendido) en rejilla 4×4."""
    cd = CARDS[b]; col = CCOL[b]
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rect(c, -400, -420, 816, 860, 0x88000000, 48); rect(c, -410, -440, 820, 860, with_alpha(0xFFFFF8EC, a), 48); c.drawRRect(RR(-394, -424, 788, 828, 38), stroke(with_alpha(col, a), 12))
    rect(c, -394, -424, 788, 110, with_alpha(col, a), 38); rect(c, -394, -350, 788, 36, with_alpha(col, a)); draw_text(c, f"TARJETA {b + 1}", 0, -342, 60, with_alpha(INK, a), shadow=False)
    for i, n in enumerate(cd):
        xx = -285 + (i % 4) * 190; yy = -200 + (i // 4) * 165
        if i == 0 and hi_first > 0: c.drawCircle(xx, yy - 30, 74 + 6 * math.sin(t * 8), fill(with_alpha(col, hi_first * a)))
        draw_text(c, str(n), xx, yy, 96, with_alpha(INK, a), shadow=False)
    if mark is not None:
        if pop(c, 250, -330, 1):
            rect(c, -120, -60, 240, 120, GREEN if mark else RED, 36); draw_text(c, "SÍ" if mark else "NO", 0, 24, 72, WHITE, shadow=False); c.restore()
    c.restore()


def s_cards(c, t, P, V):
    sid, lt, d = seg(P, t); vgrad(c, 0xFF2A1A6E, 0xFF07061E); vortex(c, t, PURP)
    if sid == "h":
        for b in range(5):
            an = (b - 2) * 9 + 3 * math.sin(t * 2 + b); magic_card(c, W / 2 + (b - 2) * 70, 1300 + abs(b - 2) * 30, .62, b, t, an)
        K.glow(c, W / 2, 1000, 260, GOLD, .6); K.emoji(c, "🔮", W / 2, 960 + 15 * math.sin(t * 4), 220); return
    if sid[0] == "c" and sid != "cta":
        b = int(sid[1]) - 1; kin = ease_io(clamp(lt / .35))
        magic_card(c, W / 2 + 900 * (1 - kin), 1240, .98, b, t, 6 * (1 - kin))
        for i in range(5):
            cx = W / 2 - 240 + i * 120; c.drawCircle(cx, 1745, 38, fill(CCOL[i] if i <= b else 0x44FFFFFF)); draw_text(c, str(i + 1), cx, 1765, 46, INK if i <= b else WHITE, shadow=False)
        bar(c, "¿ESTÁ TU NÚMERO?", 1855, 46, WHITE, INK, 1.0); return
    if sid == "rev":
        u = clamp((lt - .3) / 1.6)
        for b in range(5):
            x = 125 + b * 207; k = K.ease_back(clamp(u * 5 - b), 1.6)
            if k <= 0: continue
            c.save(); c.translate(x, 1060); c.scale(k, k); on = EXY[b]
            rect(c, -92, -120, 184, 240, 0xFFFFF8EC if on else 0x55FFFFFF, 28); c.drawRRect(RR(-92, -120, 184, 240, 28), stroke(CCOL[b], 8))
            draw_text(c, str(CARDS[b][0]), 0, 34, 110, INK if on else 0x88FFFFFF, shadow=False)
            rect(c, -70, 140, 140, 74, GREEN if on else RED, 24); draw_text(c, "SÍ" if on else "NO", 0, 194, 50, WHITE, shadow=False); c.restore()
        if pop(c, W / 2, 1460, (lt - 2.0) / .35): rect(c, -430, -100, 860, 200, GOLD, 50); draw_text(c, "1 + 4 + 8 = 13", 0, 40, 112, INK, shadow=False); c.restore()
        draw_text(c, "EJEMPLO: PENSASTE EL 13", W / 2, 1680, 50, WHITE, outline=8); confetti(c, lt - 2.2, 8, 60, 1460); return
    for b in range(5): magic_card(c, W / 2 + (b - 2) * 60, 960, .4, b, t, (b - 2) * 8)


V5903 = dict(slug="5903_tarjetas_magicas", accent=GOLD, drone=0.02, scene=s_cards, mood="misterio", music=0.05, voices=K.VOICES, send="Y QUE TE DIGA SÍ O NO", rehook=("rev", "AHORA, LA MAGIA"),
             sfx=[(f"c{i}", .05, "click", .3) for i in range(1, 6)] + [("rev", 2.0, "bell", .18)], segs=[
    dict(id="h", who="nar", say="Piensa un número del uno al treinta y uno, y te lo voy a adivinar.", cap="*PIENSA* un número", hold=.4),
    dict(id="c1", who="nar", cut=True, say="Mira la primera tarjeta: ¿está tu número?", cap="Tarjeta *1*", hold=1.6),
    dict(id="c2", who="nar", cut=True, say="Ahora la segunda: ¿está o no está?", cap="Tarjeta *2*", hold=1.6),
    dict(id="c3", who="nar", cut=True, say="La tercera, búscalo con calma.", cap="Tarjeta *3*", hold=1.6),
    dict(id="c4", who="nar", cut=True, say="La cuarta: ¿lo ves por algún sitio?", cap="Tarjeta *4*", hold=1.6),
    dict(id="c5", who="nar", cut=True, say="Y la última tarjeta: ¿está tu número?", cap="Tarjeta *5*", hold=1.6),
    dict(id="rev", who="nar", cut=True, say="Suma el primer número de cada tarjeta donde estaba. Ese es el número que has pensado.", cap="Suma el *PRIMERO*", hold=.7),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a alguien, y que solo te diga sí o no en cada tarjeta. Así lo adivinas tú.", cap="¿Te ha *SALIDO*? | *SÍ* o *NO*"),
])

# ============================ 5904 ¿QUÉ HARÍAS EN NOCHEBUENA?
DIL = {"d1": ("🦐", "LA ÚLTIMA GAMBA", ("🦐", "ME LA COMO"), ("🫴", "LA OFREZCO"), (0xFFA8481A, 0xFF2E0F04)),
       "d2": ("🧶", "JERSEY HORRIBLE", ("😍", "CARA DE ILUSIÓN"), ("😐", "LA VERDAD"), (0xFF1E6B4A, 0xFF06241A)),
       "d3": ("🗣", "EL CUÑADO SE CALIENTA", ("🔀", "CAMBIO DE TEMA"), ("🔥", "ENTRO"), (0xFF5A2A9C, 0xFF160830)),
       "d4": ("🕑", "LAS DOS DE LA MAÑANA", ("🛏", "A DORMIR"), ("🃏", "LA BARAJA"), (0xFF1C4F9C, 0xFF061536))}
TH = 1.2


def ab_cards(c, t, y, A, B, k=1.0, pick=None):
    """v62: dos cartas de dilema A (cian) y B (rosa); `pick` 0/1 resalta una."""
    for i, ((em, txt), col, x) in enumerate(((A, CYAN, 285), (B, PINK, 795))):
        kk = K.ease_back(clamp(k * 1.4 - i * .25), 1.6)
        if kk <= 0: continue
        c.save(); c.translate(x, y + 10 * math.sin(t * 3 + i)); c.scale(kk, kk); c.rotate((-1 if i == 0 else 1) * 3)
        K.glow(c, 0, 0, 300, col, .35); rect(c, -230, -270, 460, 540, 0xFF0E1124, 46); c.drawRRect(RR(-230, -270, 460, 540, 46), stroke(col, 12))
        c.drawCircle(-170, -210, 62, fill(col)); draw_text(c, "AB"[i], -170, -186, 76, INK, shadow=False)
        K.emoji(c, em, 0, -30, 220, rot=6 * math.sin(t * 4 + i)); f = K.font(52, K.TF_XBOLD); sc = min(1, 400 / K.text_w(txt, f)); draw_text(c, txt, 0, 180, 52 * sc, WHITE, shadow=False)
        c.restore()


def s_dil(c, t, P, V):
    sid, lt, d = seg(P, t); sp = spoken(P, t)
    if sid == "h":
        vgrad(c, 0xFF8A1020, 0xFF2A0410); rays(c, t, 1250, GOLD, .14)
        ab_cards(c, t, 1260, ("🦐", "ME LA COMO"), ("🫴", "LA OFREZCO"), 1.0); pointer(c, W / 2, 1650, 70 * math.sin(t * 5.5), .8, GOLD)
        if pop(c, W / 2, 870, clamp(t / .3)): rect(c, -300, -70, 600, 140, WHITE, 44); draw_text(c, "¿A o B?", 0, 30, 96, INK, shadow=False); c.restore()
        return
    if sid in DIL:
        em, q, A, B, bg = DIL[sid]; vgrad(c, *bg); u = lt - sp
        bar(c, q, 860, 62, WHITE, INK, clamp(.4 + lt / .3)); ab_cards(c, t, 1260, A, B, clamp(lt / .5))
        if u < 0: pointer(c, W / 2, 1680, 70 * math.sin(t * 5.5), .7, GOLD)
        elif u < TH:
            n = 3 - int(u / (TH / 3)); ring(c, W / 2, 1680, 120, 1 - u / TH, (GREEN, GOLD, RED)[3 - n]); draw_text(c, str(n), W / 2, 1728, 140, WHITE, shadow=False)
        else:
            s = K.ease_back(clamp((u - TH) / .2), 2.2); c.save(); c.translate(W / 2, 1690); c.scale(s, s); c.rotate(-4); rect(c, -360, -90, 720, 180, GOLD, 48); draw_text(c, "¡APÚNTALA!", 0, 38, 100, INK, shadow=False); c.restore()
        for i in range(4): c.drawCircle(W / 2 - 120 + i * 80, 1850, 20, fill(GOLD if i <= int(sid[1]) - 1 else 0x44FFFFFF))
        return
    vgrad(c, 0xFF8A1020, 0xFF2A0410); rays(c, t, 950, GOLD, .12)
    for i, l in enumerate("ABBA"):
        x = 240 + i * 200; k = K.ease_back(clamp(lt * 3 - i * .4), 1.7)
        if k > 0: c.save(); c.translate(x, 930 + 10 * math.sin(t * 4 + i)); c.scale(k, k); rect(c, -80, -95, 160, 190, CYAN if l == "A" else PINK, 34); draw_text(c, "?", 0, 46, 130, INK, shadow=False); c.restore()


V5904 = dict(slug="5904_que_harias_en_nochebuena", accent=GOLD, drone=0.0, scene=s_dil, mood="luz", music=0.06, voices=K.VOICES, send="A QUIEN CENA CONTIGO", rehook=("d3", "LA DIFÍCIL"),
             sfx=[(q, f"e{i * TH / 3:.2f}", "tick", .3) for q in DIL for i in range(3)] + [(q, f"e{TH}", "bubble", .45) for q in DIL], segs=[
    dict(id="h", who="nar", say="Cuatro decisiones de Nochebuena: apunta tu letra, sin pensarlo.", cap="¿*A* o *B*?", hold=.3),
    dict(id="d1", who="nar", cut=True, say="Queda una gamba en la bandeja: ¿te la comes, o la ofreces?", cap="Decisión *1*", hold=TH + .55),
    dict(id="d2", who="nar", cut=True, say="Te regalan un jersey horrible: ¿pones cara de ilusión, o dices la verdad?", cap="Decisión *2*", hold=TH + .55),
    dict(id="d3", who="nar", cut=True, say="Tu cuñado se empieza a calentar en la mesa: ¿cambias de tema, o entras?", cap="Decisión *3*", hold=TH + .55),
    dict(id="d4", who="nar", cut=True, say="Y son las dos de la mañana: ¿te vas a dormir, o sacas la baraja?", cap="Decisión *4*", hold=TH + .8),
    dict(id="cta", who="nar", cut=True, say="Comenta tus cuatro letras, y mándaselo a la persona con la que cenas, a ver si coincidís.", cap="Comenta tus *4 LETRAS*"),
])

VIDEOS = {"5901": V5901, "5902": V5902, "5903": V5903, "5904": V5904}
def make_scene(k, V):
    def scene(c, t, P): V["scene"](c, t, P, V)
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
