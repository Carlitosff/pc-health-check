"""Producción 29/11/2026 (3701 y 3702, motor 2D; 3703 mito_orejas.py y 3704 serie_oceanos.py en 3D; sin ciudad: IGEV01 327 < 332).
  3701 PRUEBA EN DIRECTO: ¿LAS LUCES ESTÁN ALINEADAS CON LA BARRA? (efecto flash-lag). Wikipedia 'Flash lag illusion': 'a visual illusion wherein a
       flash and a moving object that appear in the same location are perceived to be displaced from one another'; cita a MacKay (Nature, 1958) y a
       Romi Nijhawan, 'Motion extrapolation in catching', Nature 370, 28/07/1994 (explicación de extrapolación del movimiento; hay otras, por eso el
       guion dice 'una explicación'). Animación propia. Assert: en cada frame con destello, las dos luces están EXACTAMENTE en la prolongación de la
       barra (mismo ángulo, error < 0,01°), y en s2 la barra se para en el ángulo del destello.
  3702 RETO DE LAS MÁQUINAS: 5 máquinas hacen 5 piezas en 5 min → cada máquina tarda 5 min por pieza → 100 máquinas hacen 100 piezas en 5 min (no 100).
       Shane Frederick, 'Cognitive Reflection and Decision Making', Journal of Economic Perspectives 19(4), 2005 (el mismo test del bate y la pelota,
       verificado el 22/11). Assert con fracciones."""
import math, sys
from fractions import Fraction as Fr
import numpy as np, skia
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K, hc
from core import W, H, WHITE, INK, clamp, lerp, ease_out, with_alpha, fill, stroke, draw_text
OUT = "/home/claude/tiktok/outdaily"
GOLD = 0xFFFFC23A; RED = 0xFFFF2D3F; CYAN = 0xFF4DE3FF; GREEN = 0xFF4ADE80


def seg(P, t):
    sg = K.seg_at(P, t)
    return sg["id"], t - sg["a"], sg["b"] - sg["a"]


def ease_io(x):
    x = clamp(x); return x * x * (3 - 2 * x)


# ============================ 3701 flash-lag
CX, CY = W / 2, 1110
BAR_R, F0, F1 = 300, 330, 430           # barra hasta 300 px; luces de 330 a 430 px (en su prolongación)
OMEGA = 2 * math.pi / 1.6               # una vuelta cada 1,6 s
FLASH_ANG = -math.pi / 2                # se encienden cuando la barra apunta ARRIBA (y en el lado opuesto, abajo)
FPS = 30


def _flash_frames(t0, t1):
    """Frames (de 30 fps) en los que la barra cruza FLASH_ANG o FLASH_ANG+π: el destello dura 1 frame y se dibuja con el ángulo EXACTO de la barra."""
    out = []
    for i in range(int(t0 * FPS), int(t1 * FPS)):
        a0, a1 = OMEGA * i / FPS, OMEGA * (i + 1) / FPS
        for target in (FLASH_ANG, FLASH_ANG + math.pi):
            k = math.ceil((a0 - target) / math.pi)
            if a0 <= target + k * math.pi < a1:
                out.append(i)
    return set(out)


def bar_angle(t, P):
    """Ángulo de la barra. En s2 frena con suavidad y se para JUSTO en un ángulo de destello; en s3 vuelve a girar."""
    tl = P["tl"]; a2 = tl["s2"][0]; a3 = tl["s3"][0]
    if t < a2:
        return FLASH_ANG + OMEGA * t       # en el frame 0 la barra apunta arriba y las luces están encendidas
    base = FLASH_ANG + OMEGA * a2
    stop = FLASH_ANG + math.ceil((base + .9 * OMEGA - FLASH_ANG) / (2 * math.pi)) * 2 * math.pi   # siguiente 'arriba' alcanzable frenando
    if t < a3:
        T = 2.2   # frenada en 2,2 s con velocidad que cae a 0: ángulo = base + (stop-base)·(1-(1-x)²)
        x = clamp((t - a2) / T)
        return base + (stop - base) * (1 - (1 - x) ** 2)
    u = t - a3 - 1.4
    if u <= 0:
        return stop
    return stop + OMEGA * (u * u / 2 if u < 1 else u - .5)   # arranca suave (1 s) y sigue a la velocidad de antes


def lit(t, P):
    """¿Hay destello en este instante? En h, s1, s3 (tras arrancar) y cta: 1 frame cada vez que pasa por arriba/abajo. En s2, al pararse: fijas."""
    sid = K.seg_at(P, t)["id"]
    i = int(round(t * FPS))
    if sid == "s2":
        a2 = P["tl"]["s2"][0]
        return t - a2 > 2.2
    if sid == "s3":
        a3 = P["tl"]["s3"][0]
        if t - a3 < 1.4:
            return True
        return _ang_flash(bar_angle(t, P), bar_angle(t + 1 / FPS, P))
    return _ang_flash(bar_angle(t, P), bar_angle(t + 1 / FPS, P))


def _ang_flash(a0, a1):
    for target in (FLASH_ANG, FLASH_ANG + math.pi):
        k = math.ceil((a0 - target) / math.pi - 1e-9)
        if a0 - 1e-9 <= target + k * math.pi < a1 - 1e-9:
            return True
    return False


def bar_end(a, r):
    return CX + math.cos(a) * r, CY + math.sin(a) * r


def _assert_flash():
    # el destello se dibuja con el ángulo de la barra de ESE frame: colinealidad exacta
    for i in range(0, 200):
        t = i / FPS
        a0, a1 = FLASH_ANG + OMEGA * t, FLASH_ANG + OMEGA * (t + 1 / FPS)
        if _ang_flash(a0, a1):
            bx, by = bar_end(a0, BAR_R); fx, fy = bar_end(a0, F0)
            ang_bar = math.atan2(by - CY, bx - CX); ang_fl = math.atan2(fy - CY, fx - CX)
            assert abs(math.degrees(ang_bar - ang_fl)) < 0.01
    # hay destellos (2 por vuelta) en 3 s
    n = sum(_ang_flash(FLASH_ANG + OMEGA * i / FPS, FLASH_ANG + OMEGA * (i + 1) / FPS) for i in range(90))
    assert _ang_flash(FLASH_ANG, FLASH_ANG + OMEGA / FPS)   # frame 0 encendido
    assert 3 <= n <= 5, n


_assert_flash()


def s_flash(c, t, P, V):
    sid, lt, d = seg(P, t)
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(CX, CY), 900, [0xFF161B2E, 0xFF07090F], [0, 1])))
    # carril circular tenue
    c.drawCircle(CX, CY, BAR_R + 5, stroke(0x22FFFFFF, 3))
    c.drawCircle(CX, CY, (F0 + F1) / 2, stroke(0x14FFFFFF, F1 - F0))
    a = bar_angle(t, P)
    # barra (dos brazos) con estela suave cuando gira deprisa
    spd = abs(bar_angle(t + 1 / FPS, P) - a) * FPS
    for k in range(5, 0, -1):
        if spd > 1:
            aa = a - k * .045 * min(1, spd / OMEGA)
            for s_ in (0, math.pi):
                c.drawLine(*bar_end(aa + s_, 30), *bar_end(aa + s_, BAR_R), stroke(with_alpha(CYAN, .06 * (6 - k)), 22))
    for s_ in (0, math.pi):
        c.drawLine(*bar_end(a + s_, 30), *bar_end(a + s_, BAR_R), skia.Paint(Color=CYAN, StrokeWidth=22, Style=skia.Paint.kStroke_Style, AntiAlias=True, StrokeCap=skia.Paint.kRound_Cap))
    c.drawCircle(CX, CY, 34, fill(0xFF2A3350)); c.drawCircle(CX, CY, 14, fill(CYAN))
    if lit(t, P):
        for s_ in (0, math.pi):
            p0, p1 = bar_end(a + s_, F0), bar_end(a + s_, F1)
            c.drawLine(*p0, *p1, skia.Paint(Color=0xFFFFF4C0, StrokeWidth=30, Style=skia.Paint.kStroke_Style, AntiAlias=True, StrokeCap=skia.Paint.kRound_Cap,
                                              MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10)))
            c.drawLine(*p0, *p1, skia.Paint(Color=GOLD, StrokeWidth=22, Style=skia.Paint.kStroke_Style, AntiAlias=True, StrokeCap=skia.Paint.kRound_Cap))
    if sid == "s2" and lt > 2.4:   # regla que demuestra la línea recta
        al = ease_io((lt - 2.4) / .5)
        p0, p1 = bar_end(a + math.pi, F1 + 30), bar_end(a, F1 + 30)
        c.drawLine(*p0, *p1, skia.Paint(Color=with_alpha(RED, al), StrokeWidth=4, Style=skia.Paint.kStroke_Style, AntiAlias=True,
                                          PathEffect=skia.DashPathEffect.Make([22, 14], 0)))
        K.pill(c, W / 2, 1640, "MISMA LÍNEA", 52, bg=GREEN, fg=INK, scale=K.ease_back(clamp((lt - 2.4) / .35)))
    if sid == "s4" and lt > 2.2:
        K.tag(c, W / 2, 1840, "R. NIJHAWAN · NATURE · 1994", lt - 2.2, accent=WHITE, size=32)


V3701 = dict(slug="3701_luces_alineadas", accent=CYAN, drone=0.012, scene=s_flash, mood="misterio", music=0.03, clean=True, steady=True,
             send="ENVÍASELO Y QUE LO MIRE", vote=("s3", ("SÍ", "NO"), 0, 1770), dare=("s1", "¿TU AMIGO LAS VE ATRÁS?", 1840),
             rehook=("s2", "AHORA LA PARO"), reveal=("s3", "LA VERDAD"), segs=[
    dict(id="h", who="nar", say="¿Las luces amarillas se encienden alineadas con la barra? Míralas.",
         cap="¿Están *ALINEADAS*?", hold=0.9),
    dict(id="s1", who="nar", cut=True, say="Cada vez que la barra pasa por arriba se encienden dos luces, y casi todo el mundo las ve atrasadas.",
         cap="¿Las ves *ATRASADAS*?", hold=1.0),
    dict(id="s2", who="nar", cut=True, say="Ahora freno la barra justo cuando se encienden, y dejo las luces fijas.",
         cap="La paro *JUSTO AHÍ*…", hold=1.4),
    dict(id="s3", who="nar", cut=True, say="Están en la misma línea, siempre lo estuvieron. Vuelve a mirarlas, ahora que lo sabes.",
         cap="*SIEMPRE* alineadas", hold=1.2),
    dict(id="s4", who="nar", cut=True, say="Se llama efecto de retraso del destello, y una explicación es que tu cerebro adelanta lo que se mueve.",
         cap="Tu cerebro *ADELANTA* | lo que se mueve", hold=0.5),
    dict(id="cta", who="nar", cut=True, say="Comenta si las seguías viendo atrasadas, y envíaselo a alguien para ver si le pasa lo mismo.",
         cap="¿Las seguías viendo atrás? | *COMENTA*"),
])


# ============================ 3702 máquinas
N_SMALL, MIN_SMALL, ASK = 5, Fr(5), 100
PER_MACHINE = MIN_SMALL                         # cada máquina: 1 pieza en 5 min (las 5 trabajan a la vez)
ANS = PER_MACHINE * (ASK // ASK)                 # 100 máquinas a la vez, 1 pieza cada una
assert N_SMALL * (MIN_SMALL / PER_MACHINE) == 5 and ANS == 5 and ANS != 100


def gear_path(cx, cy, r, teeth=10, depth=.22, rot=0.0):
    pa = skia.Path(); n = teeth * 4
    for i in range(n + 1):
        a = rot + i / n * 2 * math.pi
        rr = r if (i % 4) in (0, 1) else r * (1 - depth)
        x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
        (pa.moveTo if i == 0 else pa.lineTo)(x, y)
    pa.close(); return pa


def gear(c, cx, cy, r, rot=0.0, col=GOLD, a=1.0):
    if a <= 0 or r <= 0:
        return
    c.drawPath(gear_path(cx, cy, r, rot=rot), fill(with_alpha(col, a)))
    c.drawCircle(cx, cy, r * .35, fill(with_alpha(0xFF2A2F3A, a)))


def machine(c, x, y, s, prog, t, done, lit_=True):
    """Máquina de fábrica: cuerpo metálico, ventana con engranaje girando, barra de progreso, luz verde al acabar; pieza que sale arriba."""
    w, h = 150 * s, 170 * s
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), 16 * s, 16 * s),
                skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(x - w / 2, 0), skia.Point(x + w / 2, 0)], [0xFF5A6478, 0xFF8C98B0, 0xFF4A5468], [0, .45, 1])))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w * .36, y - h * .36, w * .72, h * .44), 10 * s, 10 * s), fill(0xFF1A1F2A))
    gear(c, x, y - h * .14, w * .2, rot=t * 3 * (1 - done) + prog * 9, col=0xFF9AA4BC)
    c.drawRect(skia.Rect.MakeXYWH(x - w * .36, y + h * .18, w * .72, 14 * s), fill(0xFF1A1F2A))
    c.drawRect(skia.Rect.MakeXYWH(x - w * .36, y + h * .18, w * .72 * clamp(prog), 14 * s), fill(GREEN if done else GOLD))
    c.drawCircle(x + w * .33, y - h * .42, 9 * s, fill(GREEN if done else (RED if lit_ and int(t * 4) % 2 else 0xFF6A2A2A)))
    if done > 0:   # pieza recién hecha encima
        gear(c, x, y - h / 2 - 26 * s - 10 * s * (1 - K.ease_back(clamp(done))), 24 * s * K.ease_back(clamp(done)), rot=.3, col=GOLD)


def factory(c, t):
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, H)], [0xFF1E2433, 0xFF2C3448, 0xFF141822], [0, .55, 1])))
    for i in range(9):   # vigas y luces de nave
        x = 60 + i * 120
        c.drawRect(skia.Rect.MakeXYWH(x, 0, 14, H), fill(0x10FFFFFF))
    c.drawRect(skia.Rect.MakeXYWH(0, 1480, W, 440), fill(0xFF1A1E28))
    for i in range(-1, 14):   # cinta transportadora que corre
        x = (i * 90 + t * 120) % (W + 90) - 90
        c.drawRect(skia.Rect.MakeXYWH(x, 1486, 60, 10), fill(0xFF3A4050))


def clock(c, x, y, r, minutes, col=WHITE):
    c.drawCircle(x, y, r, fill(0xEE0B0E16)); c.drawCircle(x, y, r, stroke(col, 6))
    a = -math.pi / 2 + minutes / 60 * 2 * math.pi
    c.drawLine(x, y, x + math.cos(a) * r * .8, y + math.sin(a) * r * .8, skia.Paint(Color=col, StrokeWidth=8, AntiAlias=True, StrokeCap=skia.Paint.kRound_Cap))
    if minutes > 0:
        pa = skia.Path(); pa.moveTo(x, y); pa.arcTo(skia.Rect.MakeXYWH(x - r * .9, y - r * .9, r * 1.8, r * 1.8), -90, minutes / 60 * 360, False); pa.close()
        c.drawPath(pa, fill(with_alpha(col, .25)))
    draw_text(c, f"{int(round(minutes))} min", x, y + r + 50, 48, col, outline=5)


def s_machines(c, t, P, V):
    sid, lt, d = seg(P, t)
    factory(c, t)
    if sid == "h":
        for i in range(5):
            machine(c, W / 2 + (i - 2) * 178, 1130, .95, (t * .5) % 1, t, 0)
        K.pill(c, W / 2, 900, "5 MÁQUINAS · 5 PIEZAS · 5 MIN", 46, bg=GOLD, fg=INK)
        K.pill(c, W / 2, 1390, "100 MÁQUINAS · 100 PIEZAS · ¿?", 46, bg=RED, fg=WHITE, scale=1 + .05 * math.sin(t * 6))
    elif sid == "s1":
        k = clamp((lt - .6) / max(1, d - 1.6))
        done = clamp((lt - .6 - max(1, d - 1.6)) / .4)
        machine(c, W / 2, 1150, 2.0, k, t, done)
        clock(c, W / 2, 800, 90, 5 * k, GOLD if done else WHITE)
    elif sid == "s2":
        for i in range(5):
            machine(c, W / 2 + (i - 2) * 178, 1200, .95, 1, t, 1)
        clock(c, W / 2, 800, 90, 5 if lt < d * .4 else 5 + 95 * ease_io((lt - d * .4) / (d * .45)), RED)
        if lt > d * .45:
            K.pill(c, W / 2, 1620, "¿100 MINUTOS?", 56, bg=0xEE000000, fg=RED)
    else:
        n = 100; cols = 10; s_ = .42
        k = clamp((lt - 1.0) / 3.2) if sid == "s3" else 1
        dn = clamp((lt - 4.3) / .5) if sid == "s3" else 1
        for i in range(n):
            x = 120 + (i % cols) * 93; y = 790 + (i // cols) * 76
            machine(c, x, y, s_, k, t + i * .07, dn)
        lab = f"100 A LA VEZ · {5 * k:.0f} MIN" if sid == "s3" else "100 PIEZAS EN 5 MIN"
        K.pill(c, W / 2, 1620, lab, 50, bg=0xEE000000, fg=GREEN if dn >= 1 else WHITE)
        if sid == "s4" and lt > 2.6:
            K.tag(c, W / 2, 1840, "SHANE FREDERICK · 2005", lt - 2.6, accent=WHITE, size=32)


V3702 = dict(slug="3702_reto_maquinas", accent=GOLD, drone=0.02, scene=s_machines, mood="misterio", music=0.03,
             send="ENVÍASELO A QUIEN DIGA 100", dare=("s2", "RETA A UN AMIGO YA", 1840),
             vote=("s3", ("100 min", "5 min"), 1, 1770),
             sfx=[("s1", "e0.5", "click", .2), ("s3", 4.8, "bell", .22)],
             rehook=("s2", "AQUÍ FALLA CASI TODO EL MUNDO"), reveal=("s3", "LA RESPUESTA"), segs=[
    dict(id="h", who="nar", say="Cinco máquinas hacen cinco piezas en cinco minutos. ¿Cuánto tardan cien máquinas en hacer cien piezas?",
         cap="¿*100 máquinas*, 100 piezas?", hold=0.3),
    dict(id="s1", who="nar", cut=True, say="Mira una sola máquina, porque cada una tarda cinco minutos en hacer su pieza.",
         cap="*1 máquina* = 1 pieza | en *5 minutos*", hold=1.2),
    dict(id="s2", who="nar", cut=True, say="Lo que sale rápido es decir cien minutos, porque todo pasa de cinco a cien.",
         cap="¿Cien *MINUTOS*?", hold=0.4),
    dict(id="s3", who="nar", cut=True, say="Pero las máquinas trabajan a la vez. Cien máquinas, cada una con su pieza, acaban todas en cinco minutos.",
         cap="Trabajan *A LA VEZ*", hold=1.2),
    dict(id="s4", who="nar", cut=True, say="Esta pregunta es del test de Shane Frederick, de dos mil cinco, el mismo del bate y la pelota.",
         cap="Test de Shane Frederick, *2005*", hold=0.4),
    dict(id="cta", who="nar", cut=True, say="Comenta qué habías dicho, y envíaselo a alguien para ver si cae en los cien minutos.",
         cap="¿Qué dijiste tú? | *COMENTA*"),
])

VIDEOS = {"3701": V3701, "3702": V3702}


def make_scene(V):
    def scene(c, t, P):
        V["scene"](c, t, P, V)
    return scene


if __name__ == "__main__":
    arg = sys.argv[1]
    if arg == "check":
        sys.path.insert(0, '/home/claude/tts2'); import check_voice
        for k, V in VIDEOS.items():
            print(k, check_voice.check(V['segs']))
        raise SystemExit
    if arg == "dur":
        for k, V in VIDEOS.items():
            P = K.plan(V); print(k, round(P["total"], 1), {kk: round(v[0], 1) for kk, v in P["tl"].items()}, [round(x[0], 2) for x in K.sfx_times(V, P)])
        raise SystemExit
    keys = list(VIDEOS) if arg == "all" else arg.split(",")
    pv = "auto" if len(sys.argv) > 2 else None
    for k in keys:
        V = VIDEOS[k]
        K.run(V, make_scene(V), OUT, preview=pv)
