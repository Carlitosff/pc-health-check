"""Producción 03/12/2026 — RETO 10.000, día 4. 2D (este archivo) + CIUDAD (ciudad_guion_4109_ciudad_345.py).
  (4001 top 5 lo más sucio, del 02/12, dio ERROR 'timeout' en Metricool y nunca se publicó: se reprograma hoy a las 10:00 = EXPLOTAR ranking.)
  4101 EXPLORAR · EXPERIMENTO EN DIRECTO CON EL ESPECTADOR (no publicado en 7 días): el truco del 1089. Calculado con assert para TODOS los
       números de 3 cifras con primera − última ≥ 2. El 1089 está escrito en una nota pegada desde el frame 0 (re-visionado). VOZ NUEVA.
  4103 EXPLOTAR · MITO de crianza/Navidad con voto: '¿la vitamina C evita el resfriado?' → NO. Hemilä y Chalker, Cochrane 2013 (CD000980.pub4):
       'Regular ingestion of vitamin C had no effect on common cold incidence in the ordinary population'; 'Twenty-nine trial comparisons
       involving 11,306 participants'; 'In adults the duration of colds was reduced by 8% ... and in children by 14%'; 'Five trials involving
       a total of 598 marathon runners, skiers and soldiers' RR 0.48 = 'vitamin C halved the common cold risk'; terapéutica tras los síntomas
       'showed no consistent effect'; ensayos de ≥0,2 g/día. supertonic:4.
  4104 EXPLORAR · COMPARACIÓN DE ESCALA (no publicada en 7 días): un millón / mil millones / un billón de segundos. Cálculo propio con assert.
       Agricultura: hace unos 12.000 años (Neolítico) → hace 31.700 años nadie cultivaba. supertonic:4."""
import math, sys
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K, hc
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80; PURP = 0xFFB98CFF; ORANGE = 0xFFFF9A2E


def seg(P, t):
    sg = K.seg_at(P, t)
    return sg["id"], t - sg["a"], sg["b"] - sg["a"]


def ease_io(x):
    x = clamp(x); return x * x * (3 - 2 * x)


def rect(c, x, y, w, h, col, r=0):
    if r:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r), fill(col))
    else:
        c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), fill(col))


def bg(c, top, bot):
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [top, bot])))


def sparkles(c, t, n=40, col=PURP, seed=5, a=1.0):
    rng = np.random.default_rng(seed)
    for i in range(n):
        x = rng.uniform(0, W); y = (rng.uniform(0, H) - t * rng.uniform(20, 60)) % H
        tw = .5 + .5 * math.sin(t * rng.uniform(2, 5) + i)
        c.drawCircle(x, y, rng.uniform(2, 6), fill(with_alpha(col, .5 * tw * a)))


# ============================ 4101 el truco del 1089
def trick(n):
    a, b, cc = n // 100, n // 10 % 10, n % 10
    r = cc * 100 + b * 10 + a
    d = n - r
    rd = int(f"{d:03d}"[::-1])
    return d, rd, d + rd


CASES = [n for n in range(100, 1000) if n // 100 - n % 10 >= 2]
assert all(trick(n)[2] == 1089 for n in CASES) and len(CASES) == 360
EX_DIGITS = [n for n in CASES]
STEPS = ["1. Piensa *3 CIFRAS*", "2. 1ª cifra > última (+2)", "3. Dale la *VUELTA* y *RESTA*", "4. Otra *VUELTA* y *SUMA*"]


def note(c, x, y, t, a=1.0, glowk=0.0):
    """Nota adhesiva con el 1089 pegada desde el frame 0 (pequeña, ladeada; en s5 se ilumina)."""
    c.save(); c.translate(x, y); c.rotate(-8 + 2 * math.sin(t * 1.3))
    if glowk > 0:
        K.glow(c, 0, 0, 260, GOLD, glowk)
    rect(c, -95, -85, 190, 170, with_alpha(0xFFFFE066, a), 10)
    rect(c, -40, -98, 80, 26, with_alpha(0x88FFFFFF, a), 4)
    draw_text(c, "1089", 0, 22, 62, with_alpha(0xFF3A2A10, a), shadow=False)
    c.restore()


def slot(c, t, x, y, size, col, seed):
    rng = np.random.default_rng(int(t * 12) + seed)
    txt = "".join(str(rng.integers(0, 10)) for _ in range(3))
    hc.big(c, txt, x, y, size, col, 1.0, outline=10)


def s_1089(c, t, P, V):
    sid, lt, d = seg(P, t)
    bg(c, 0xFF1A0F33, 0xFF07040F)
    sparkles(c, t)
    order = ["h", "s1", "s2", "s3", "s4", "s5", "cta"]
    i = order.index(sid)
    # bola de cristal con números que giran dentro (h–s3)
    if i <= 3:
        K.glow(c, W / 2, 1120, 330, PURP, .55 + .15 * math.sin(t * 3))
        K.emoji(c, "🔮", W / 2, 1120, 430 + 12 * math.sin(t * 2))
        slot(c, t, W / 2, 1090, 120, WHITE, 1)
        # lista de pasos que se va llenando (sirve para pausar)
        for j in range(4):
            if j <= max(0, i) and not (sid == "h" and j > 0):
                y = 1420 + j * 70
                k = ease_out(clamp((lt - .2) / .4)) if j == i else 1.0
                rect(c, 150, y - 30, (W - 300) * k, 60, 0xAA000000, 30)
                if k > .6:
                    txt = STEPS[j].replace("*", "")
                    draw_text(c, txt, W / 2, y + 14, 38, GOLD if j == i else WHITE, shadow=False)
    if sid == "s1":
        # ejemplo mudo de la regla: 7 _ 3  (7 − 3 = 4 ≥ 2)
        pass
    if sid in ("s4", "s5", "cta"):
        K.glow(c, W / 2, 820 if sid == "cta" else 1080, 380, GOLD, .7)
        yy = 820 if sid == "cta" else 1080
        hc.big(c, "1089", W / 2, yy, 260 if sid != "cta" else 200, GOLD, lt if sid == "s4" else 9, outline=16)
        if sid == "s4" and lt > d * .45:
            # tres ejemplos al vuelo: siempre sale 1089
            for j, n in enumerate((732, 941, 520)):
                dd, rd, s = trick(n)
                k = ease_out(clamp((lt - d * .45 - j * .35) / .35))
                draw_text(c, f"{n} → {dd:03d} + {rd:03d} = {s}", W / 2, 1380 + j * 66, 40, with_alpha(WHITE, k), shadow=False)
    note_glow = 0.0
    if sid == "s5":
        note_glow = .6 + .3 * math.sin(lt * 6)
        # flecha hacia la nota
        k = ease_out(clamp(lt / .5))
        c.drawLine(W / 2, 1300, lerp(W / 2, 900, k), lerp(1300, 1620, k), stroke(GOLD, 12))
    note(c, 965, 1720, t, 1.0, note_glow)


V4101 = dict(slug="4101_truco_1089", accent=PURP, drone=0.02, scene=s_1089, mood="misterio", music=0.04, voices=K.VOICES_NEW,
             send="A TU AMIGO MÁS LISTO", dare=("s3", "MÁNDASELO A QUIEN SE CREE UN GENIO", 1840),
             rehook=("s3", "PAUSA SI LO NECESITAS"), reveal=("s4", "TU NÚMERO"),
             sfx=[("s4", .1, "bell", .2), ("s5", .2, "click", .2)], segs=[
    dict(id="h", who="nar", say="Piensa un número de tres cifras. Voy a adivinar el resultado.",
         cap="Piensa un número de *3 CIFRAS*", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="Que la primera cifra sea más grande que la última, al menos por dos.",
         cap="La *PRIMERA* cifra, | mayor que la *ÚLTIMA*", hold=0.6),
    dict(id="s2", who="nar", cut=True, say="Ahora dale la vuelta, y resta ese número al tuyo.",
         cap="Dale la *VUELTA* | y *RESTA*", hold=1.0),
    dict(id="s3", who="nar", cut=True, say="Al resultado dale otra vez la vuelta, y suma los dos números.",
         cap="Otra *VUELTA* | y *SUMA*", hold=1.2),
    dict(id="s4", who="nar", cut=True, say="Te ha salido mil ochenta y nueve. Y no es magia: sale siempre.",
         cap="*1089* · sale *SIEMPRE*", hold=0.4),
    dict(id="s5", who="nar", cut=True, say="Y ahora mira la nota amarilla de abajo: estaba ahí desde el primer segundo.",
         cap="Estaba ahí | *DESDE EL PRINCIPIO*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a tu amigo más listo, y cuéntame en los comentarios si te ha salido.",
         cap="¿Te salió? | *COMENTA*"),
])


# ============================ 4103 mito vitamina C (Cochrane 2013)
TRIALS, PEOPLE = 29, 11306


def people_grid(c, x0, y0, cols, rows, t, sick_every, seed, label, col, a=1.0):
    rng = np.random.default_rng(seed)
    sick = set(rng.choice(cols * rows, size=(cols * rows) // sick_every, replace=False).tolist())
    for i in range(cols * rows):
        x = x0 + (i % cols) * 62; y = y0 + (i // cols) * 70
        K.emoji(c, "🤧" if i in sick else "🙂", x, y + 3 * math.sin(t * 3 + i), 54, alpha=a)
    draw_text(c, label, x0 + (cols - 1) * 31, y0 - 60, 40, col)


def s_vitc(c, t, P, V):
    sid, lt, d = seg(P, t)
    bg(c, 0xFF2A1406, 0xFF0B0603)
    # naranjas que caen siempre (movimiento constante)
    rng = np.random.default_rng(4)
    for i in range(14):
        x = rng.uniform(60, W - 60); sp = rng.uniform(120, 260)
        y = (rng.uniform(0, H) + t * sp) % (H + 200) - 100
        K.emoji(c, "🍊", x, y, rng.uniform(50, 90), alpha=.25, rot=t * 40 + i * 30)
    if sid == "h":
        K.glow(c, W / 2, 1150, 340, ORANGE, .6)
        s = 1 + .06 * math.sin(t * 5)
        K.emoji(c, "🍊", W / 2 - 170, 1150, 300 * s, rot=-8)
        K.emoji(c, "🤧", W / 2 + 190, 1170, 260, rot=6 * math.sin(t * 8))
        hc.big(c, "?", W / 2 + 10, 1450, 180, GOLD, 1.0, outline=12)
    elif sid == "s1":
        k = ease_out(clamp(lt / 1.2))
        people_grid(c, 170, 1000, 6, 5, t, 3, 1, "VITAMINA C", ORANGE, k)
        people_grid(c, 620, 1000, 6, 5, t, 3, 2, "PLACEBO", CYAN, k)
    elif sid == "s2":
        people_grid(c, 170, 1000, 6, 5, t, 3, 1, "VITAMINA C", ORANGE)
        people_grid(c, 620, 1000, 6, 5, t, 3, 2, "PLACEBO", CYAN)
        if lt > .6:
            hc.big(c, "= LO MISMO", W / 2, 1400, 110, GREEN, lt - .6, outline=12)
    elif sid == "s3":
        # barra de un resfriado de 7 días: niños −14 % ≈ 1 día
        k = ease_out(clamp((lt - .4) / 1.2))
        for j, (lab, days, col) in enumerate((("SIN VITAMINA C", 7.0, CYAN), ("NIÑOS CON VITAMINA C", 7.0 * (1 - .14 * k), ORANGE))):
            y = 1060 + j * 200
            draw_text(c, lab, W / 2, y - 30, 40, WHITE)
            rect(c, 120, y, (W - 240) * days / 7, 70, col, 35)
            for dd in range(1, 7):
                c.drawLine(120 + (W - 240) * dd / 7, y + 8, 120 + (W - 240) * dd / 7, y + 62, stroke(0x55000000, 4))
        if lt > 1.8:
            K.pill(c, W / 2, 1420, "CASI 1 DÍA MENOS", 52, bg=GOLD, fg=0xFF10131F, scale=K.ease_back(K.prog(lt, 1.8, 2.1)))
    elif sid == "s4":
        for j, em in enumerate(("🏃", "⛷️", "🪖")):
            kk = ease_out(clamp((lt - .3 * j) / .4))
            K.emoji(c, em, 250 + j * 290, 1060 + 20 * math.sin(t * 4 + j), 190 * kk, alpha=kk)
        k = ease_out(clamp((lt - 1.2) / 1.0))
        rect(c, 150, 1300, W - 300, 70, 0x66FFFFFF, 35)
        rect(c, 150, 1300, (W - 300) * (1 - .52 * k), 70, RED, 35)
        draw_text(c, "RIESGO DE RESFRIARSE", W / 2, 1270, 38, WHITE)
        if lt > 2.2:
            K.pill(c, W / 2, 1450, "LA MITAD", 60, bg=GREEN, fg=0xFF10131F, scale=K.ease_back(K.prog(lt, 2.2, 2.5)))
    elif sid == "s5":
        K.emoji(c, "🤒", W / 2 - 160, 1120, 240)
        K.emoji(c, "🍊", W / 2 + 160, 1120, 200, rot=10 * math.sin(t * 3))
        if lt > .8:
            hc.big(c, "SIN EFECTO CLARO", W / 2, 1400, 84, GOLD, lt - .8, outline=10)
    else:
        K.emoji(c, "🍊", W / 2 - 150, 860, 190, rot=20 * math.sin(t * 2))
        K.emoji(c, "🤧", W / 2 + 150, 860, 190)


V4103 = dict(slug="4103_mito_vitamina_c", accent=ORANGE, drone=0.02, scene=s_vitc, mood="luz", music=0.035,
             send="A QUIEN TE DA ZUMO SI ESTORNUDAS", dare=("s1", "MÁNDASELO A TU MADRE", 1840),
             vote=("s2", ("SÍ", "NO"), 1, 1770), rehook=("s4", "ESPERA… EL GIRO"), reveal=("s2", "LA RESPUESTA"),
             sfx=[("s2", .5, "bell", .18)], segs=[
    dict(id="h", who="nar", say="¿Tomar vitamina C evita que te resfríes? Vota antes de verlo.",
         cap="¿La vitamina C *EVITA* el resfriado?", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="Se hicieron veintinueve experimentos con once mil personas, que tomaban vitamina C o un placebo.",
         cap="*29* experimentos · *11.306* personas", hold=0.25),
    dict(id="s2", who="nar", cut=True, say="Resultado: se resfriaron lo mismo, con vitamina C o sin ella.",
         cap="Se resfriaron *LO MISMO*", hold=0.4),
    dict(id="s3", who="nar", cut=True, say="Eso sí, en los niños duró un poco menos: casi un día, en un resfriado de una semana.",
         cap="Niños: | casi *1 DÍA* menos", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Y lo más raro: en maratonianos y soldados, el riesgo bajó a la mitad.",
         cap="Maratonianos y soldados: | *LA MITAD*", hold=0.3),
    dict(id="s5", who="nar", cut=True, say="Pero tomarla ya resfriado no mostró un efecto claro.",
         cap="Ya resfriado: | *SIN EFECTO CLARO*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien te da zumo cada vez que te resfrías, y dime si te lo creías.",
         cap="¿Te lo creías? | *COMENTA*"),
])


def ov_vitc(c, t, P):
    sid, lt, d = seg(P, t)
    if sid in ("s1", "s4") and lt > 1.4:
        K.tag(c, W / 2, 1840, "HEMILÄ Y CHALKER · COCHRANE · 2013", lt - 1.4, accent=WHITE, size=30)


# ============================ 4104 escala: un millón, mil millones y un billón de segundos
YEAR = 365.25 * 86400
D_MILLON = 1e6 / 86400; Y_MILM = 1e9 / YEAR; Y_BILLON = 1e12 / YEAR
assert 11.5 < D_MILLON < 11.6 and 31.6 < Y_MILM < 31.8 and 31600 < Y_BILLON < 31800
# lunes 00:00 + 11,57 días = viernes de la semana siguiente (día 11 desde el lunes = viernes)
assert int(D_MILLON) % 7 == 4  # 0 = lunes → 4 = viernes
AGRI = 12000
assert Y_BILLON - AGRI > 19000


def s_escala(c, t, P, V):
    sid, lt, d = seg(P, t)
    bg(c, 0xFF04142A, 0xFF02060C)
    sparkles(c, t, 50, CYAN, 7, .7)
    # reloj que corre siempre
    ang = t * 6
    cx, cy = W / 2, 1060
    if sid == "h":
        K.glow(c, cx, cy, 330, CYAN, .5)
        c.drawCircle(cx, cy, 250, fill(0xFF0E2238)); c.drawCircle(cx, cy, 250, stroke(CYAN, 10))
        for k in range(12):
            a = k * math.pi / 6
            c.drawLine(cx + 210 * math.cos(a), cy + 210 * math.sin(a), cx + 235 * math.cos(a), cy + 235 * math.sin(a), stroke(WHITE, 8))
        c.drawLine(cx, cy, cx + 220 * math.sin(ang), cy - 220 * math.cos(ang), stroke(RED, 8))
        c.drawCircle(cx, cy, 14, fill(WHITE))
        hc.big(c, "1.000.000.000 s", W / 2, 1450, 96, GOLD, 1.0, outline=12)
    elif sid == "s1":
        # calendario: del lunes al viernes de la semana siguiente
        k = clamp(lt / (d * .8))
        days = ["L", "M", "X", "J", "V", "S", "D"]
        for i in range(14):
            x = 150 + (i % 7) * 130; y = 960 + (i // 7) * 150
            on = i <= 11 * k
            rect(c, x - 55, y - 55, 110, 110, CYAN if on else 0x33FFFFFF, 18)
            draw_text(c, days[i % 7], x, y + 18, 50, 0xFF04142A if on else WHITE, shadow=False)
        K.pill(c, W / 2, 1330, f"{int(11.574 * k * 10) / 10:.1f} DÍAS".replace(".", ","), 58, bg=0xEE000000, fg=GOLD)
    elif sid in ("s2", "s3", "s4"):
        # línea de tiempo que hace zoom hacia atrás
        if sid == "s2":
            span = lerp(.1, 40, ease_io(lt / (d * .7)))
        elif sid == "s3":
            span = lerp(40, 34000, ease_io(lt / (d * .6)))
        else:
            span = 34000
        x0, x1, y = 110, W - 110, 1180
        c.drawLine(x0, y, x1, y, stroke(WHITE, 6))
        px = lambda yrs: x1 - (x1 - x0) * min(1, yrs / span)
        draw_text(c, "HOY", x1, y + 70, 36, WHITE)
        # marca 32 años
        xm = px(Y_MILM)
        c.drawCircle(xm, y, 18, fill(GOLD))
        if span < 200:
            draw_text(c, "32 AÑOS", xm, y - 50, 44, GOLD)
            K.emoji(c, "🎂", xm, y + 110, 120)
        if sid != "s2":
            xb = px(Y_BILLON)
            c.drawCircle(xb, y, 20, fill(RED))
            if span > 20000:
                draw_text(c, "31.700 AÑOS", xb + 60, y - 50, 44, RED)
                K.emoji(c, "🛖", xb + 70, y + 110, 120)
                xa = px(AGRI)
                c.drawCircle(xa, y, 14, fill(GREEN))
                draw_text(c, "1ª COSECHA", xa, y + 75, 32, GREEN)
                K.emoji(c, "🌾", xa, y + 150, 90)
        if sid == "s4":
            k = ease_out(clamp((lt - .3) / .5))
            rect(c, 100, 1420, W - 200, 200, 0xEE000000, 30)
            draw_text(c, "INGLÉS: BILLION = 1.000.000.000", W / 2, 1495, 44, GOLD, shadow=False, alpha=k)
            draw_text(c, "ESPAÑOL: BILLÓN = 1.000.000.000.000", W / 2, 1575, 44, CYAN, shadow=False, alpha=k)
    else:
        K.emoji(c, "🎂", W / 2, 1700, 220 + 15 * math.sin(t * 4))
        hc.big(c, "¿CUÁNTOS AÑOS TIENES?", W / 2, 880, 80, GOLD, 1.0, outline=10)


V4104 = dict(slug="4104_escala_segundos", accent=CYAN, drone=0.02, scene=s_escala, mood="epico", music=0.04,
             send="A QUIEN ESTÁ A PUNTO DE CUMPLIR 32", dare=("s2", "MÁNDASELO A QUIEN TIENE 31", 1840),
             rehook=("s3", "AHORA, UN BILLÓN"), reveal=("s2", "LA RESPUESTA"),
             sfx=[("s1", "e0.2", "tick", .15), ("s2", .6, "bell", .16)], segs=[
    dict(id="h", who="nar", say="¿Cuánto tiempo son mil millones de segundos? Piénsalo antes de verlo.",
         cap="¿*MIL MILLONES* de segundos?", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="Un millón de segundos son once días y medio: de un lunes, al viernes de la semana siguiente.",
         cap="*1 millón* = *11 días* y medio", hold=0.25),
    dict(id="s2", who="nar", cut=True, say="Pero mil millones son casi treinta y dos años: si tienes treinta y uno, estás a punto de cumplirlos.",
         cap="*Mil millones* = *32 AÑOS*", hold=0.3),
    dict(id="s3", who="nar", cut=True, say="Y un billón son treinta y un mil setecientos años: entonces nadie sabía cultivar la tierra.",
         cap="*1 billón* = *31.700 AÑOS*", hold=0.4),
    dict(id="s4", who="nar", cut=True, say="Ojo: en inglés, bílion son mil millones, no un billón.",
         cap="*BILLION* no es | un *BILLÓN*", hold=0.4),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien va a cumplir treinta y dos, y comenta tu edad.",
         cap="¿Tu edad? | *COMENTA*"),
])

VIDEOS = {"4101": V4101, "4103": V4103, "4104": V4104}
OVERLAYS = {"4103": ov_vitc}


def make_scene(V, key):
    def scene(c, t, P):
        V["scene"](c, t, P, V)
        if key in OVERLAYS:
            OVERLAYS[key](c, t, P)
    return scene


if __name__ == "__main__":
    arg = sys.argv[1]
    keys = list(VIDEOS) if len(sys.argv) < 3 or sys.argv[2] in ("prev",) else sys.argv[2].split(",")
    if arg == "check":
        sys.path.insert(0, '/home/claude/tts2'); import check_voice
        for k in keys:
            V = VIDEOS[k]; vo = V.get("voices", {}).get("nar")
            print(k, check_voice.check(V['segs'], speed=vo[1] if vo else 1.1, voice=vo[0] if vo else None), flush=True)
        raise SystemExit
    if arg == "dur":
        for k in keys:
            V = VIDEOS[k]; P = K.plan(V); print(k, round(P["total"], 1), {kk: round(v[0], 1) for kk, v in P["tl"].items()}); K.hook_lint(V)
        raise SystemExit
    ks = list(VIDEOS) if arg == "all" else arg.split(",")
    pv = "auto" if len(sys.argv) > 2 and sys.argv[2] == "prev" else None
    for k in ks:
        V = VIDEOS[k]
        K.run(V, make_scene(V, k), OUT, preview=pv)
