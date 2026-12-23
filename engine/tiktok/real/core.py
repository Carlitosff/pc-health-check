"""Núcleo de los vídeos 'realistas': plan de voz multi-hablante, overlays (subtítulos, contador, quiz,
etiquetas), efectos de cámara, audio masterizado y render."""
import math, os, random, subprocess, sys, types
import numpy as np
import skia

sys.path.insert(0, "/home/claude/tiktok")
import voice, curio, curio2
from engine import (W, H, SR, INK, WHITE, TF_BLACK, TF_XBOLD, TF_BOLD, Captions, clamp, lerp, prog, ease_out,
                    ease_in_out, ease_back, ease_elastic, with_alpha, fill, stroke, font, text_w, draw_text, pill,
                    Mixer, render)

HANDLE = "@construimosunaciudad"
# v3 (26/10/2026): voces Piper de locutores reales (más humanas que Kokoro en español)
# v4 (31/10/2026, pedido de Carlos: 'menos robótica'): síntesis por FRASE completa (piperS) en vez de por cláusula
# -> la entonación ya no 'cierra' en cada coma; velocidad 1,12 -> 1,04 (sonaba atropellada) y más variación prosódica.
# v5 (31/10/2026 noche): Carlos elige la muestra C = Kokoro em_santa, 'respetando los tiempos, las comas':
# síntesis por cláusula con su puntuación + silencios explícitos (kokoro_tts.synth_paced). Piper queda de respaldo.
# v8 (04/11/2026 noche): Carlos elige la voz 5 (Supertonic 3, sid 4) 'que respete más las pausas'. Ver tts2/supertonic_tts.py
VOICES_ST4 = {"nar": ("supertonic:4", 1.1), "q": ("supertonic:4", 1.14)}  # v8 (05/11–03/12); pierde el A/B del 04/12
VOICES_ALEX = {"nar": ("kokoroN:em_alex", 1.08), "q": ("kokoroN:em_alex", 1.12)}  # v6-v7 (01/11-04/11), respaldo
VOICES_SANTA = {"nar": ("kokoroP:em_santa", 1.0), "q": ("kokoroP:em_santa", 1.06)}  # v5 (31/10–01/11)
VOICES_NEW = {"nar": ("supertonicR:5", 1.18), "q": ("supertonicR:5", 1.2)}  # v41 (30/11): candidata E (Supertonic 3 sid 5, voz masculina, ritmo reel) para el A/B de 5 días
VOICES = dict(VOICES_NEW)  # v45 (04/12): gana el A/B de 5 días (supertonicR:5, ritmo reel): +1,5 s de tiempo medio y −3 pts de skip
VOICES_PIPER = {"nar": ("piperS:es_ES-davefx-medium:0", 1.04), "q": ("piperS:es_ES-sharvard-medium:1", 1.02)}
COUNT_DUR = 2.5
GAP = 0.08
GREEN = 0xFF2FD46B
QCOL = 0xFFFF7AD9
SCRATCH = "/home/claude/tiktok/prev/"
LOOP_DUR = 0.45  # v6: fundido final al frame 0 (bucle invisible)
os.makedirs(SCRATCH, exist_ok=True)


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


# ------------------------------------------------------------------ plan
def plan(V):
    """V['segs']: lista de dicts con id, who ('nar'|'q'), say, cap y opcional quiz=dict(a,b,ans).
    Tras un segmento con quiz se inserta la cuenta atrás 'id_count'."""
    segs = []
    for s in V["segs"]:
        segs.append(dict(s))
        if s.get("quiz"):
            segs.append(dict(id=s["id"] + "_count", kind="count", cap="¿*A* o *B*?"))
    cur = 0.0
    placed, cap_items = [], []
    for sg in segs:
        if sg.get("kind") == "count":
            a, b = cur, cur + COUNT_DUR
            cap_items.append((a, b, sg["cap"], [a + 0.05, a + 0.3, a + 0.55], "q"))
            sg["a"], sg["b"] = a, b
            cur = b
            continue
        vname, speed = V.get("voices", VOICES)[sg["who"]]  # v41: V["voices"] = voz por vídeo (A/B de voz 30/11)
        aud = voice._synth_cached(sg["say"], vname, speed)
        d = len(aud) / voice.VSR
        warp = voice.speech_warp(aud)
        start = cur + 0.04
        placed.append((sg["who"], start, aud))
        b = start + d + GAP + sg.get("hold", 0.0)
        sg["a"], sg["b"], sg["speech"] = cur, b, (start, start + d)
        chunks = [ch.strip() for ch in sg["cap"].split("|") if ch.strip()]
        allw = [w for ch in chunks for w in ch.split()]
        tot = sum(len(w.strip("*¡!¿?")) + 1 for w in allw)
        acc, times = 0, []
        for w in allw:
            times.append(start + warp(acc / tot))
            acc += len(w.strip("*¡!¿?")) + 1
        k = 0
        for ci, ch in enumerate(chunks):
            n = len(ch.split())
            t_in = times[k] - 0.08
            t_out = times[k + n] - 0.04 if k + n < len(times) else b
            cap_items.append((cur if ci == 0 else max(cur, t_in), t_out, ch, times[k:k + n], sg["who"]))
            k += n
        cur = b
    total = cur + 0.5
    segs[-1]["b"] = total + 1
    n = int((total + 1) * SR)
    vo = {"nar": np.zeros(n), "q": np.zeros(n)}
    for who, start, aud in placed:
        sig = voice._resample(aud)
        i = int(start * SR)
        j = min(n, i + len(sig))
        vo[who][i:j] += sig[: j - i]
    caps = Captions([(a, b, txt) for (a, b, txt, _, _) in cap_items], y=470, size=88, max_w=900, hl=V["accent"])
    for it, (_, _, _, times, who) in zip(caps.items, cap_items):
        it["times"] = (times + [times[-1]] * len(it["words"]))[: len(it["words"])] if times else [it["a"]] * len(it["words"])
        it["hl"] = QCOL if who == "q" else V["accent"]
    first = caps.items[0]
    first["a"] = -0.5
    first["times"] = [-0.3] * len(first["times"])
    caps.draw = types.MethodType(_cap_draw, caps)
    caps.hook_end = segs[0]["b"] - 0.05
    tl = {sg["id"]: (sg["a"], sg["b"]) for sg in segs}
    hl_times = [tt for it in caps.items for (w, hl), tt in zip(it["words"], it["times"]) if hl and tt > 0.3]
    return dict(segs=segs, tl=tl, vo=vo, caps=caps, total=total, hl_times=hl_times)


def _cap_draw(self, c, t):
    it = self.active(t)
    if not it:
        return
    old = self.hl
    self.hl = it.get("hl", old)
    if it["a"] < getattr(self, "hook_end", 0):
        # v5 (27/10): GANCHO XL. La frase del gancho sale un 20% más grande, sobre una banda oscura degradada
        # (legible sobre cualquier fondo) y ya completa en el frame 0 -> la miniatura/primer frame se entiende solo.
        # Motivo: en IG el 'reel view rate' (>3 s) separa los vídeos de 1.000-2.000 vistas (60-72%) de los de 100-250 (23-50%).
        os_, ow_ = self.size, self.max_w
        self.size, self.max_w = os_ * 1.2, 980
        out = prog(t, it["b"] - 0.08, it["b"])
        band = skia.GradientShader.MakeLinear([(0, self.y - 330), (0, self.y + 360)],
                                              [0x00000000, with_alpha(0xFF000000, 0.42 * (1 - out)),
                                               with_alpha(0xFF000000, 0.42 * (1 - out)), 0x00000000], [0, 0.3, 0.7, 1])
        c.drawRect(skia.Rect.MakeXYWH(0, self.y - 330, W, 690), skia.Paint(Shader=band))
        curio2.captions_draw(self, c, t)
        self.size, self.max_w = os_, ow_
    else:
        curio2.captions_draw(self, c, t)
    self.hl = old


def seg_at(P, t):
    cur = P["segs"][0]
    for sg in P["segs"]:
        if sg["a"] <= t:
            cur = sg
    return cur


def local(P, sid, t):
    a, b = P["tl"].get(sid, (1e9, 1e9))
    return t - a, b - a


# ------------------------------------------------------------------ fondo de estrellas con paralaje
class Stars:
    def __init__(self, seed=1, n=900):
        rnd = random.Random(seed)
        self.layers = []
        for depth, count, rmax in ((0.15, n // 2, 1.6), (0.35, n // 3, 2.4), (0.7, n // 6, 3.4)):
            pts = [(rnd.uniform(-1.5, 1.5) * W, rnd.uniform(-1.5, 1.5) * H, rnd.uniform(0.6, rmax),
                    rnd.uniform(0.35, 1.0), rnd.uniform(0, 6.28), rnd.random()) for _ in range(count)]
            self.layers.append((depth, pts))
        # banda de la Vía Láctea
        self.band = [(rnd.gauss(0, 1) * 1.4 * W, rnd.gauss(0, 0.16) * W, rnd.uniform(0.5, 1.6), rnd.uniform(0.1, 0.45))
                     for _ in range(2200)]

    def draw(self, c, t, camx=0.0, camy=0.0, zoom=1.0, alpha=1.0, streak=0.0, band=True):
        if band:
            c.save()
            c.translate(W / 2 - camx * 0.05, H / 2 - camy * 0.05)
            c.rotate(-32)
            sh = skia.GradientShader.MakeLinear([(0, -260), (0, 260)], [0x00000000, with_alpha(0xFF6A5A9A, 0.22 * alpha),
                                                                       with_alpha(0xFF9A8AC0, 0.30 * alpha),
                                                                       with_alpha(0xFF6A5A9A, 0.22 * alpha), 0x00000000],
                                                [0, 0.3, 0.5, 0.7, 1])
            c.drawRect(skia.Rect.MakeLTRB(-2 * W, -260, 2 * W, 260), skia.Paint(Shader=sh))
            p = skia.Paint(AntiAlias=True)
            for (x, y, r, a) in self.band:
                p.setColor(with_alpha(0xFFE8E4FF, a * alpha))
                c.drawCircle(x, y, r, p)
            c.restore()
        p = skia.Paint(AntiAlias=True)
        for depth, pts in self.layers:
            z = 1 + (zoom - 1) * depth
            for (x, y, r, a, ph, tint) in pts:
                sx = (x - camx * depth) * z + W / 2
                sy = (y - camy * depth) * z + H / 2
                sx = (sx + 3 * W) % (3 * W) - W
                sy = (sy + 3 * H) % (3 * H) - H
                if -20 < sx < W + 20 and -20 < sy < H + 20:
                    tw = 0.75 + 0.25 * math.sin(t * (1 + 2 * tint) + ph)
                    col = 0xFFFFFFFF if tint < 0.6 else (0xFFBFD4FF if tint < 0.85 else 0xFFFFE2B8)
                    if streak > 0.01:
                        dx, dy = sx - W / 2, sy - H / 2
                        L = streak * depth * 0.6
                        q = skia.Paint(AntiAlias=True, Color=with_alpha(col, a * tw * alpha), StrokeWidth=r * 1.4,
                                       Style=skia.Paint.kStroke_Style, StrokeCap=skia.Paint.kRound_Cap)
                        c.drawLine(sx, sy, sx + dx * L, sy + dy * L, q)
                    else:
                        p.setColor(with_alpha(col, a * tw * alpha))
                        c.drawCircle(sx, sy, r * z ** 0.3, p)


def glow(c, x, y, r, color, a=1.0):
    sh = skia.GradientShader.MakeRadial((x, y), r, [with_alpha(color, a), with_alpha(color, a * 0.35), with_alpha(color, 0)],
                                        [0, 0.25, 1])
    c.drawCircle(x, y, r, skia.Paint(Shader=sh, AntiAlias=True, BlendMode=skia.BlendMode.kPlus))


def vignette(c, strength=0.55):
    sh = skia.GradientShader.MakeRadial((W / 2, H / 2), H * 0.72, [0x00000000, with_alpha(0xFF000000, strength)], [0.55, 1])
    c.drawPaint(skia.Paint(Shader=sh))


_grain = None


def grain(c, t, amount=0.05):
    global _grain
    if _grain is None:
        rng = np.random.default_rng(5)
        imgs = []
        for k in range(6):
            g = rng.normal(0.5, 0.2, (H // 2, W // 2))
            a = np.clip(g, 0, 1)
            rgba = np.zeros((H // 2, W // 2, 4), np.uint8)
            v = (a * 255).astype(np.uint8)
            rgba[..., 0] = rgba[..., 1] = rgba[..., 2] = v
            rgba[..., 3] = 255
            imgs.append(skia.Image.fromarray(rgba, colorType=skia.kRGBA_8888_ColorType))
        _grain = imgs
    img = _grain[int(t * 24) % len(_grain)]
    p = skia.Paint(Alphaf=amount, BlendMode=skia.BlendMode.kOverlay)
    c.drawImageRect(img, skia.Rect.MakeWH(W, H), skia.SamplingOptions(), p)


# ------------------------------------------------------------------ overlays
def counter(c, t, lt, text_fn, label, accent, y=1390, dur=1.6, size=128):
    """text_fn(p) devuelve el texto para el progreso p (0..1)."""
    if lt < 0:
        return
    s = ease_back(prog(lt, 0, 0.35), 2.2)
    p = ease_out(prog(lt, 0.1, dur))
    txt = text_fn(p)
    f = font(size)
    w = text_w(txt, f)
    if w > 980:
        size = size * 980 / w
    bump = 1 + 0.08 * math.exp(-max(0, lt - dur) * 6) * (lt > dur)
    c.save()
    c.translate(W / 2, y)
    c.scale(s * bump, s * bump)
    glow(c, 0, -size * 0.3, size * 2.2, accent, 0.18)
    draw_text(c, txt, 0, size * 0.36, size, WHITE, outline=16)
    c.restore()
    if label:
        pill(c, W / 2, y + size * 0.62 + 30, label, 38, bg=accent, fg=INK, scale=ease_back(prog(lt, 0.3, 0.6)))


def fmt(n, dec=0):
    if dec:
        s = f"{n:,.{dec}f}"
    else:
        s = f"{int(round(n)):,}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def tag(c, x, y, txt, lt, accent=WHITE, size=34, line_to=None):
    s = ease_back(prog(lt, 0, 0.3), 2.2)
    if s <= 0:
        return
    if line_to:
        c.drawLine(x, y, line_to[0], line_to[1], stroke(with_alpha(WHITE, 0.8 * clamp(s)), 3))
        c.drawCircle(line_to[0], line_to[1], 6, fill(WHITE))
    pill(c, x, y, txt, size, bg=accent, fg=INK, scale=s)


def quiz(c, t, P, sid, accent):
    """Panel A/B: aparece en el segmento sid, cuenta atrás en sid_count, revelación en el siguiente."""
    a0, _ = P["tl"].get(sid, (1e9, 0))
    if t < a0:
        return 0.0
    segs = P["segs"]
    idx = [i for i, s in enumerate(segs) if s["id"] == sid][0]
    q = segs[idx]["quiz"]
    ca, cb = P["tl"][sid + "_count"]
    ra, rb = segs[idx + 2]["a"], segs[idx + 2]["b"]
    rb = min(rb, ra + 1.7)
    if t > rb:
        return 0.0
    lt = t - a0
    rv = clamp((t - ra) / 0.45) if t >= ra else 0.0
    fade = 1 - prog(t, rb - 0.35, rb)
    dim = 0.45 * clamp(lt / 0.3) * fade
    c.drawRect(skia.Rect.MakeWH(W, H), fill(with_alpha(0xFF000000, dim)))
    y = 1330
    for side, (lab, xx) in enumerate(((q["a"], 285), (q["b"], 795))):
        s = ease_back(prog(lt, 0.05 + 0.12 * side, 0.4 + 0.12 * side), 2.0) * (0.7 + 0.3 * fade) * (fade > 0.01)
        if s <= 0:
            continue
        ok = q["ans"] == "ab"[side]
        state = "n" if rv == 0 else ("r" if ok else "w")
        c.save()
        c.translate(xx, y)
        sc = s * (1 + (0.08 * math.exp(-(t - ra) * 4) if state == "r" else 0) - (0.05 * rv if state == "w" else 0))
        c.scale(sc, sc)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-235, -95, 470, 190), 40, 40)
        c.drawRRect(rr.makeOffset(0, 10), fill(0x66000000))
        base = with_alpha(0xFF101426, 0.78)
        bord = WHITE
        if state == "r":
            base = with_alpha(GREEN, 0.35 + 0.4 * rv)
            bord = GREEN
        elif state == "w":
            base = with_alpha(0xFF101426, 0.6)
            bord = 0xFF6B7088
        c.drawRRect(rr, fill(base))
        c.drawRRect(rr, stroke(bord, 7))
        c.drawCircle(-175, 0, 42, fill(WHITE if state != "w" else 0xFF6B7088))
        draw_text(c, "AB"[side], -175, 22, 56, INK, shadow=False)
        f = font(52)
        lw = text_w(lab, f)
        sz = 52 if lw < 300 else 52 * 300 / lw
        draw_text(c, lab, 40, sz * 0.36, sz, WHITE if state != "w" else 0xFF9AA0B8, shadow=False)
        if state == "r":
            ps = ease_back(clamp(rv * 1.8), 2.5)
            c.save(); c.translate(205, -85); c.scale(ps, ps)
            c.drawCircle(0, 0, 40, fill(GREEN)); c.drawCircle(0, 0, 40, stroke(WHITE, 6))
            pth = skia.Path(); pth.moveTo(-17, 0); pth.lineTo(-4, 14); pth.lineTo(19, -13)
            c.drawPath(pth, stroke(WHITE, 9)); c.restore()
        c.restore()
    # cuenta atrás
    if ca <= t < cb:
        lt2 = t - ca
        step = (COUNT_DUR - 0.1) / 3
        n = 3 - min(2, int(lt2 / step))
        sub = (lt2 % step) / step
        x0, y0 = W / 2, 1110
        c.drawCircle(x0, y0 + 8, 105, fill(0x66000000))
        c.drawCircle(x0, y0, 105, fill(with_alpha(0xFF101426, 0.9)))
        arc = skia.Path()
        arc.addArc(skia.Rect.MakeXYWH(x0 - 90, y0 - 90, 180, 180), -90, 360 * (1 - clamp(lt2 / (COUNT_DUR - 0.1))))
        c.drawPath(arc, stroke(accent, 16))
        sc = 1 + 0.35 * math.exp(-sub * 7)
        c.save(); c.translate(x0, y0); c.scale(sc, sc)
        draw_text(c, str(n), 0, 46, 130, WHITE, shadow=False)
        c.restore()
    return dim


def cta(c, t, lt, accent, send=None, follow=True):
    """v64 (23/12): follow=False (V['follow']=False) quita el botón SEGUIR: un solo CTA cuando el vídeo pide ENVIAR."""
    s = ease_back(prog(lt, 0, 0.35), 2.2) if follow else 0
    pulse = 1 + 0.05 * math.sin(t * 8)
    if not follow:
        if send:
            send_pill(c, t, lt, send)
        return
    c.save()
    c.translate(W / 2, 1180)
    c.scale(s * pulse, s * pulse)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-250, -70, 500, 140), 70, 70)
    c.drawRRect(r.makeOffset(0, 10), fill(0x66000000))
    c.drawRRect(r, fill(0xFFFE2C55))
    draw_text(c, "+ SEGUIR", 0, 30, 76, WHITE, shadow=False)
    c.restore()
    hs = ease_back(prog(lt, 0.4, 0.8))
    if hs > 0:
        pill(c, W / 2, 1340, HANDLE, 44, bg=accent, fg=INK, scale=hs)
    if send:
        send_pill(c, t, lt, send)


def plane_icon(c, x, y, s, col=INK):
    """Avión de papel (icono de 'enviar' de Instagram)."""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-18)
    p = skia.Path(); p.moveTo(-30, -4); p.lineTo(32, -26); p.lineTo(10, 30); p.lineTo(2, 6); p.close()
    c.drawPath(p, fill(col))
    q = skia.Path(); q.moveTo(2, 6); q.lineTo(32, -26); q.lineTo(-4, 2); q.close()
    c.drawPath(q, fill(with_alpha(WHITE, 0.55)))
    c.restore()


def send_pill(c, t, lt, txt, y=1500):
    """v7 (29/10): llamada a ENVIAR. En IG 2026 los 'sends' (compartir por DM) son la señal que más alcance da a
    no-seguidores; el reel con más compartidos (dedo flotante, 8) fue de los que más vistas sumó. Pill blanca con
    avión de papel que sale volando en bucle hacia arriba a la derecha."""
    s = ease_back(prog(lt, 0.75, 1.1), 2.2)
    if s <= 0:
        return
    f = font(40, TF_XBOLD)
    w = text_w(txt, f) + 70
    c.save(); c.translate(W / 2, y); c.scale(s, s)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2 - 34, -46, w + 68, 92), 46, 46)
    c.drawRRect(r.makeOffset(0, 8), fill(0x66000000))
    c.drawRRect(r, fill(WHITE))
    c.drawString(txt, -w / 2 + 70, 15, f, fill(INK))
    k = ((lt - 1.1) % 1.6) / 1.6 if lt > 1.1 else 0.0
    px, py = -w / 2 + 24 + 120 * ease_in_out(clamp(k * 1.6 - 0.6)), -30 * ease_in_out(clamp(k * 1.6 - 0.6))
    a = 1 - clamp((k - 0.75) / 0.25)
    c.saveLayerAlpha(None, int(255 * a))
    plane_icon(c, px, py, 1.0 + 0.1 * math.sin(t * 6))
    c.restore()
    c.restore()


def watermark(c):
    f = font(36, TF_XBOLD)
    w = text_w(HANDLE, f)
    x, y = W / 2 - w / 2, 232
    c.drawString(HANDLE, x, y, f, stroke(with_alpha(0xFF000000, 0.5), 8))
    c.drawString(HANDLE, x, y, f, fill(with_alpha(WHITE, 0.75)))


def kick(P, t):
    k = 0.0
    for tw in P["hl_times"]:
        if 0 <= t - tw < 0.5:
            k = max(k, math.exp(-(t - tw) * 9))
    return k


def hook_extras(c, t, V, total):
    """v4: insignia de serie (V['badge']) y aviso de bucle abierto (V['tease']) solo en los 3,5 s del gancho
    (después se quitan para no pisar subtítulos de 2-3 líneas). La insignia vuelve en el CTA final."""
    y = 288
    if V.get("badge"):
        on = t < 3.5 or t > total - 3.0
        if on:
            a = clamp(min(t - 0.15, 3.5 - t if t < 3.5 else t - (total - 3.0)) / 0.25)
            s = ease_back(prog(t, 0.15, 0.5), 2.0) if t < 3.5 else 1.0
            pill(c, W / 2, y, V["badge"], 28, bg=V["accent"], fg=INK, alpha=a, scale=s * (1 + 0.02 * math.sin(t * 3)))
    tease = V.get("tease")
    if tease and 0.5 < t < 3.5 and not V.get("badge"):
        a = clamp((t - 0.5) / 0.25) * clamp((3.5 - t) / 0.3)
        s = ease_back(prog(t, 0.5, 0.85), 2.4)
        # v13 (03/11): la pill iba a y=288, DEBAJO del gancho XL de 3 líneas (se veía un manchón rosa entre las letras)
        pill(c, W / 2, V.get("tease_y", 672), tease, 28, bg=0xFFFE2C55, fg=WHITE, alpha=a, scale=s * (1 + 0.04 * math.sin(t * 10)))


def dare(c, t, V, P):
    """v24 (13/11): ENVÍO EN CALIENTE. V['dare']=(seg, 'TEXTO'[, y]) saca la pill de enviar (avión de papel) DURANTE la pregunta,
    antes de la solución, 3 s desde el inicio de ese segmento. Motivo: 7 días seguidos con 0 envíos con la llamada solo en el CTA,
    cuando ya se sabe la respuesta y no hay a quién retar; el impulso de 'a ver si mi amigo lo saca' existe mientras no se sabe."""
    d = V.get("dare")
    if not d:
        return
    sid, txt = d[0], d[1]
    y = d[2] if len(d) > 2 else 1500
    a = P["tl"].get(sid, (None,))[0]
    if a is None or not (a <= t < a + 3.2):
        return
    lt = t - a
    out = clamp((a + 3.2 - t) / 0.3)
    c.saveLayerAlpha(None, int(255 * out))
    send_pill(c, t, lt + 0.75, txt, y=y)
    c.restore()


def vote(c, t, V, P):
    """v35 (24/11): VOTO EN PANTALLA. V['vote']=(seg_revelación, ('SÍ','NO'), índice_correcto[, y]).
    Dos botones grandes en el gancho (desde el frame 0, se leen SIN SONIDO y en la portada) que laten por turnos
    como si alguien dudara; al empezar el segmento de revelación vuelven 2,8 s: el incorrecto se tacha y cae,
    el correcto crece con un sello verde ✓. Motivo: el MITO lleva 3 semanas siendo el peor (642–963 vistas,
    7–12 s de tiempo medio) y casi no tiene comentarios: la pregunta tiene que verse como una votación a la
    que se responde en comentarios (SÍ/NO), y la respuesta tiene que tener un momento visual propio."""
    v = V.get("vote")
    if not v:
        return
    sid, opts, ok = v[0], v[1], v[2]
    y = v[3] if len(v) > 3 else 1600
    a = P["tl"].get(sid, (None,))[0]
    f = font(64, TF_BLACK)
    ws = [text_w(o, f) for o in opts]
    bw = max(max(ws) + 110, 300)
    n = len(opts)
    if n == 2:
        xs = (W / 2 - bw / 2 - 30, W / 2 + bw / 2 + 30)
    else:  # v47 (06/12): voto a 3 o más (p. ej. '1','2','3' en 'dos verdades y una mentira')
        bw = min(bw, (W - 100) / n - 24)
        xs = tuple(W / 2 + (i - (n - 1) / 2) * (bw + 24) for i in range(n))
    cols = (0xFF1B2030,) * n  # neutros en la pregunta: el color lo pone la respuesta
    hook_on = t < 3.4
    rev_on = a is not None and a <= t < a + 2.8
    if not (hook_on or rev_on):
        return
    if hook_on:
        al = clamp((3.4 - t) / 0.3)
        for i, (o, x) in enumerate(zip(opts, xs)):
            beat = 0.5 + 0.5 * math.sin(t * 5.5 + i * 2 * math.pi / n)
            sc = 1 + 0.06 * beat
            _vote_btn(c, x, y, bw, o, cols[i], al, sc, glow=beat)
        return
    lt = t - a
    out = clamp((a + 2.8 - t) / 0.3)
    for i, (o, x) in enumerate(zip(opts, xs)):
        if i == ok:
            sc = 1 + 0.25 * ease_back(prog(lt, 0.25, 0.6), 2.2)
            xx = x + (W / 2 - x) * ease_out(prog(lt, 0.25, 0.7))
            _vote_btn(c, xx, y, bw, o, GREEN, out, sc, glow=1)
            st = ease_back(prog(lt, 0.55, 0.85), 3.0)
            if st > 0:
                c.save(); c.translate(xx + bw * sc / 2 - 10, y - 70); c.rotate(-14); c.scale(st, st)
                c.drawCircle(0, 0, 58, fill(with_alpha(0xFF0B0D14, out)))
                c.drawCircle(0, 0, 50, fill(with_alpha(GREEN, out)))
                p = skia.Path(); p.moveTo(-24, 2); p.lineTo(-6, 20); p.lineTo(26, -18)
                c.drawPath(p, stroke(with_alpha(WHITE, out), 12))
                c.restore()
        else:
            k = ease_out(prog(lt, 0.1, 0.45))
            al = out * (1 - 0.65 * k)
            c.save(); c.translate(0, 120 * ease_out(prog(lt, 0.5, 1.4)))
            _vote_btn(c, x, y, bw, o, 0xFF5A5F6E, al, 1 - 0.15 * k)
            if k > 0:
                c.drawLine(x - bw / 2 * k, y + 40, x + bw / 2 * k, y - 40, stroke(with_alpha(WHITE, out), 12))
            c.restore()


def _vote_btn(c, x, y, bw, txt, col, al, sc, glow=0.0):
    f = font(64, TF_BLACK)
    c.save(); c.translate(x, y); c.scale(sc, sc)
    rc = skia.Rect.MakeXYWH(-bw / 2, -62, bw, 124)
    r = skia.RRect.MakeRectXY(rc, 40, 40)
    if glow > 0:
        g = 10 * glow
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(rc.left() - g, rc.top() - g, rc.right() + g, rc.bottom() + g), 40 + g, 40 + g),
                    fill(with_alpha(col, 0.35 * glow * al)))
    c.drawRRect(r.makeOffset(0, 10), fill(with_alpha(0xFF000000, 0.45 * al)))
    c.drawRRect(r, fill(with_alpha(col, al)))
    c.drawRRect(r, stroke(with_alpha(WHITE, al), 6))
    w = text_w(txt, f)
    c.drawString(txt, -w / 2, 23, f, fill(with_alpha(WHITE, al)))
    c.restore()


def rehook_t(V, P):
    rh = V.get("rehook")
    if not rh:
        return None
    return P["tl"].get(rh[0], (None,))[0]


def rehook(c, t, V, P):
    """v8 (30/10): RE-GANCHO A MITAD DE VÍDEO. Métricas 27-29/10: view rate >3 s alto (65-77%) pero tiempo medio
    13-16 s en vídeos de 30-40 s -> se pierde a la gente hacia la mitad y el reel no pasa del techo de ~1.300 vistas.
    V['rehook']=(id_segmento, 'ESPERA… LO MEJOR VIENE AHORA'): al empezar ese segmento sale una pill amarilla con
    franjas de aviso que tiembla 1,8 s + punch-in de cámara + riser/pop (patrón de interrupción para retener)."""
    a = rehook_t(V, P)
    if a is None or not (a <= t < a + 1.9):
        return
    lt = t - a
    s = ease_back(prog(lt, 0, 0.28), 2.6) * (1 - prog(lt, 1.6, 1.9))
    if s <= 0:
        return
    txt = V["rehook"][1]
    f = font(40, TF_XBOLD)
    w = text_w(txt, f)
    sh = math.sin(lt * 70) * 6 * math.exp(-lt * 3)
    c.save(); c.translate(W / 2 + sh, 298); c.scale(s * 0.88, s * 0.88); c.rotate(-2)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2 - 50, -46, w + 100, 92), 18, 18)
    c.drawRRect(r.makeOffset(0, 9), fill(0x77000000))
    c.drawRRect(r, fill(0xFFFFD21A))
    c.save(); c.clipRRect(r, doAntiAlias=True)
    for k in range(-30, 30):  # franjas de aviso en los bordes
        x = k * 34 + (lt * 120) % 34
        for yy in (-46, 34):
            p = skia.Path(); p.moveTo(x, yy); p.lineTo(x + 17, yy); p.lineTo(x + 5, yy + 12); p.lineTo(x - 12, yy + 12); p.close()
            c.drawPath(p, fill(0xFF111111))
    c.restore()
    c.drawString(txt, -w / 2, 14, f, fill(0xFF111111))
    c.restore()


def reveal_t(V, P):
    rv = V.get("reveal")
    if not rv:
        return None
    return P["tl"].get(rv[0], (None,))[0]


def reveal(c, t, V, P):
    """v9 (31/10): CUENTA ATRÁS VISIBLE HASTA LA REVELACIÓN. Métricas 29/10 a 48 h: techo de ~1.300 vistas y tiempo
    medio 11-18 s en vídeos de 31-40 s (la mitad se va antes de la respuesta). V['reveal']=(id_segmento, 'LA RESPUESTA')
    dibuja, desde que acaba el gancho hasta ese segmento, una pill negra con reloj y segundos restantes
    ('LA RESPUESTA EN 9s') que baja en tiempo real: bucle abierto con fecha de cierre visible. En los 3 últimos
    segundos late en rojo con tic sonoro; al llegar estalla '¡AHORA!' 0,7 s."""
    a = reveal_t(V, P)
    if a is None:
        return
    t0 = max(getattr(P["caps"], "hook_end", 3.0) + 0.2, 3.6)  # tras el gancho y la pill de tease/serie
    ra = rehook_t(V, P)
    if ra is not None and ra <= t < ra + 1.9:  # no pisar el re-gancho
        return
    if t0 <= t < a:
        rem = a - t
        n = int(math.ceil(rem))
        hot = rem < 3.0
        txt = f"{V['reveal'][1]} EN {n}s"
        f = font(34, TF_XBOLD)
        w = text_w(txt, f)
        s = ease_back(prog(t, t0, t0 + 0.3), 2.2)
        beat = 1 + (0.1 * max(0.0, 1 - (1 - rem % 1.0) * 6) if hot else 0.0)
        c.save(); c.translate(W / 2, 300); c.scale(s * beat, s * beat)
        r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2 - 78, -36, w + 112, 72), 36, 36)
        c.drawRRect(r.makeOffset(0, 6), fill(0x66000000))
        c.drawRRect(r, fill(0xFFE8213A if hot else with_alpha(0xFF0B0E1A, 0.88)))
        c.drawRRect(r, stroke(with_alpha(WHITE, 0.9 if hot else 0.35), 4))
        # reloj: esfera + aguja que gira y arco del tiempo que queda
        cx = -w / 2 - 36
        c.drawCircle(cx, 0, 22, stroke(WHITE, 4))
        frac = clamp(rem / max(0.1, a - t0))
        arc = skia.Path(); arc.addArc(skia.Rect.MakeXYWH(cx - 14, -14, 28, 28), -90, 360 * frac); arc.lineTo(cx, 0); arc.close()
        c.drawPath(arc, fill(with_alpha(WHITE, 0.55)))
        ang = -math.pi / 2 + (t * 2 * math.pi)
        c.drawLine(cx, 0, cx + math.cos(ang) * 16, math.sin(ang) * 16, stroke(WHITE, 3))
        c.drawString(txt, -w / 2 + 6, 12, f, fill(WHITE))
        c.restore()
    elif a <= t < a + 0.7:
        lt = t - a
        s = ease_back(prog(lt, 0, 0.2), 3.0) * (1 - prog(lt, 0.5, 0.7))
        if s > 0:
            c.save(); c.translate(W / 2, 300); c.scale(s, s); c.rotate(-3)
            pill(c, 0, 0, "¡AHORA!", 46, bg=0xFF2FD46B, fg=INK)
            c.restore()


# ------------------------------------------------------------------ frame + audio + run
def make_frame(V, P, scene):
    total = P["total"]

    def draw_frame(c, t):
        # v11 (01/11): V['steady']=True -> ilusiones EN DIRECTO (perseguidor lila, Troxler, postimágenes) necesitan
        # que el punto de fijación no se mueva ni un píxel: sin punch-in, sin sacudidas de beat y sin destellos
        # (cualquier movimiento 'resetea' la adaptación de la retina y la ilusión no aparece).
        steady = V.get("steady", False)
        k = 0.0 if steady else kick(P, t)
        c.save()
        # v4 (26/10): punch-in de gancho (zoom 1.22 -> 1 en 0,55 s) para cortar el scroll en el 1er segundo
        z = 1 + 0.035 * k + (0.0 if steady else 0.22 * (1 - ease_out(clamp(t / 0.55))))
        ra = rehook_t(V, P)
        if ra is not None and t >= ra and not steady:  # v8: punch-in del re-gancho
            z += 0.07 * math.exp(-(t - ra) * 5)
        c.translate(W / 2 + math.sin(t * 61) * 4 * k, H / 2)
        c.scale(z, z)
        c.translate(-W / 2, -H / 2)
        scene(c, t, P)
        c.restore()
        if not V.get("clean"):
            vignette(c)
            grain(c, t)
        quiz_dim = 0
        for sg in P["segs"]:
            if sg.get("quiz"):
                quiz(c, t, P, sg["id"], V["accent"])
        sg = seg_at(P, t)
        if sg["id"] == "cta":
            cta(c, t, t - sg["a"], V["accent"], V.get("send"), V.get("follow", True))
        c.drawRect(skia.Rect.MakeXYWH(0, 0, W * t / total, 10), fill(V["accent"]))
        watermark(c)
        hook_extras(c, t, V, total)
        rehook(c, t, V, P)
        reveal(c, t, V, P)
        dare(c, t, V, P)
        vote(c, t, V, P)
        P["caps"].draw(c, t)
        if steady:
            return
        if 0.03 < t < 0.2:  # destello inicial (pattern interrupt); v5: el frame 0 queda limpio (portada/autoplay)
            c.drawPaint(fill(with_alpha(WHITE, 0.5 * (1 - (t - 0.03) / 0.17))))
        # flash de transición en cada segmento narrado nuevo
        for s2 in P["segs"]:
            if s2.get("cut") and 0 <= t - s2["a"] < 0.12:
                c.drawPaint(fill(with_alpha(WHITE, 0.25 * (1 - (t - s2["a"]) / 0.12))))

    # v6 (28/10): BUCLE INVISIBLE. En los últimos LOOP_DUR s el vídeo se funde con su propio frame 0 (gancho XL
    # + visual inicial), así al reiniciarse en IG no hay corte: el espectador 'cae' otra vez en el gancho y
    # se suman revisionados (sube el tiempo medio y las vistas). V['loop']=False lo desactiva.
    if not V.get("loop", True):
        return draw_frame

    def looped(c, t):
        draw_frame(c, t)
        k = (t - (total - LOOP_DUR)) / LOOP_DUR
        if k > 0:
            c.saveLayerAlpha(None, int(255 * smooth(k)))
            draw_frame(c, 0.0)
            c.restore()
    return looped


MOODS = {  # progresiones (frecuencias de la fundamental de cada acorde, Hz) + tipo de acorde
    "misterio": ([110.0, 87.31, 130.81, 98.0], "m"),     # Am F C G
    "epico": ([73.42, 116.54, 87.31, 130.81], "m"),      # Dm Bb F C
    "luz": ([130.81, 98.0, 110.0, 87.31], "M"),          # C G Am F
}


def _onepole(x, a):
    # filtro paso bajo de un polo vectorizado por bloques (suficiente para suavizar el pad)
    from scipy.signal import lfilter
    return lfilter([1 - a], [1, -a], x)


def music_bed(n, V, P):
    """v10 (31/10): CAMA MUSICAL. Hasta ahora el fondo era solo un dron de 55 Hz: en IG más del 60% ve con sonido y
    los reels virales de datos llevan música. Se genera por código (sin licencias): pad de 4 acordes a ~96 BPM,
    arpegio 'pluck' en corcheas que ENTRA tras el gancho y se intensifica tras el re-gancho, bajo suave, y un HUECO de
    silencio de 0,35 s justo antes de la revelación (V['reveal']) para que el dato caiga en seco. V['mood'] elige la
    progresión ('misterio' por defecto, 'epico', 'luz'); V['music']=0 la desactiva."""
    roots, kind = MOODS.get(V.get("mood", "misterio"), MOODS["misterio"])
    bpm = V.get("bpm", 96)
    beat = 60.0 / bpm
    bar = 4 * beat
    tt = np.arange(n) / SR
    out = np.zeros(n)
    third = 1.189207 if kind == "m" else 1.259921  # 3ª menor / mayor
    chord_iv = [1.0, third, 1.498307]
    ci = (tt // bar).astype(int) % len(roots)
    # pad: 3 voces x 2 osciladores desafinados, envolvente suave por compás
    pos = (tt % bar) / bar
    penv = np.clip(pos / 0.18, 0, 1) * np.clip((1 - pos) / 0.12, 0, 1) ** 0.5
    for k, iv in enumerate(chord_iv):
        f = np.array(roots)[ci] * 2 * iv
        ph = np.cumsum(f) / SR * 2 * np.pi
        out += (np.sin(ph) + 0.6 * np.sin(ph * 1.003 + k) + 0.25 * np.sin(2 * ph)) * penv * 0.22
    # bajo: fundamental en negras con caída
    bpos = (tt % beat) / beat
    fb = np.array(roots)[ci]
    out += np.sin(np.cumsum(fb) / SR * 2 * np.pi) * np.exp(-bpos * 3.5) * 0.35
    # arpegio pluck en corcheas (raíz, 3ª, 5ª, octava)
    e8 = beat / 2
    step = (tt // e8).astype(int)
    epos = (tt % e8)
    arp_iv = np.array([1.0, third, 1.498307, 2.0])[step % 4]
    fa = np.array(roots)[ci] * 4 * arp_iv
    arp = np.sin(np.cumsum(fa) / SR * 2 * np.pi) * np.exp(-epos * 14)
    hook_end = getattr(P["caps"], "hook_end", 2.5)
    lvl = np.clip((tt - hook_end) / 0.6, 0, 1) * 0.45
    ra = rehook_t(V, P)
    if ra is not None:
        lvl = lvl + np.clip((tt - ra) / 0.3, 0, 1) * 0.25
    out += arp * lvl
    out = _onepole(out, 0.82)
    rv = reveal_t(V, P)
    if rv is not None:  # hueco de silencio antes de la revelación y vuelta suave
        g = np.ones(n)
        g[(tt > rv - 0.35) & (tt < rv)] = 0.0
        back = (tt >= rv) & (tt < rv + 0.5)
        g[back] = (tt[back] - rv) / 0.5
        out *= g
    return out / (np.abs(out).max() + 1e-9)


# v39 (28/11): SFX SINTETIZADOS Y PROGRAMADOS. V['sfx'] = [(seg, segundos_desde_inicio_del_segmento, tipo[, volumen]), ...]
# tipos: 'bell' (campanada de bronce: parciales inarmónicos 0,56/0,92/1,19/1,71/2,0/2,74/3,0 con caída larga), 'tick' (reloj),
# 'bubble' (burbuja con barrido de tono hacia arriba), 'click' (palanca). Así lo que se VE (campanada, burbuja) también SUENA en su frame.
def _sfx_wave(kind, f0=None):
    if kind == "bell":
        f0 = f0 or 392.0; dur = 2.6; tt = np.arange(int(dur * SR)) / SR
        parts = [(.56, 1.0, .9), (.92, .7, 1.3), (1.19, .55, 1.6), (1.71, .4, 2.2), (2.0, .65, 2.6), (2.74, .3, 3.4), (3.0, .25, 3.8)]
        w = sum(a * np.sin(2 * np.pi * f0 * r * tt + r) * np.exp(-tt * k) for r, a, k in parts)
        w *= np.minimum(1, tt / .004)
        return w / np.abs(w).max()
    if kind == "tick":
        tt = np.arange(int(.05 * SR)) / SR; w = np.sin(2 * np.pi * 3100 * tt) * np.exp(-tt * 160)
        return w / np.abs(w).max()
    if kind == "bubble":
        tt = np.arange(int(.12 * SR)) / SR; f = (f0 or 520) * (1 + 6 * tt)
        w = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 30) * np.minimum(1, tt / .003)
        return w / np.abs(w).max()
    if kind == "click":
        tt = np.arange(int(.04 * SR)) / SR; w = (np.sin(2 * np.pi * 1700 * tt) + .5 * np.sin(2 * np.pi * 620 * tt)) * np.exp(-tt * 120)
        return w / np.abs(w).max()
    raise ValueError(kind)


def sfx_times(V, P):
    """[(t_absoluto, tipo, vol)] de V['sfx'] según el plan (para dibujar lo mismo que suena)."""
    out = []
    for e in V.get("sfx", []):
        sid, off, kind = e[0], e[1], e[2]; vol = e[3] if len(e) > 3 else .25
        sg = [x for x in P["segs"] if x["id"] == sid][0]
        # offset numérico = desde el inicio del segmento; 'e1.5' = 1,5 s después de que acabe la voz de ese segmento (golpes en la pausa)
        base = sg["a"] + off if not isinstance(off, str) else sg.get("speech", (sg["a"], sg["a"]))[1] + float(off[1:])
        out.append((base, kind, vol))
    return out


def sfx_apply(m, V, P):
    for t0, kind, vol in sfx_times(V, P):
        w = _sfx_wave(kind) * vol; i = int(t0 * SR)
        if i >= len(m.buf):
            continue
        n = min(len(w), len(m.buf) - i); m.buf[i:i + n] += w[:n]


def build_audio(V, P, path, extra=None):
    total = P["total"]
    m = Mixer(total)
    n = min(len(m.buf), len(P["vo"]["nar"]))
    m.buf[:n] += P["vo"]["nar"][:n] + P["vo"]["q"][:n]
    for sg in P["segs"]:
        a = sg["a"]
        if sg.get("cut"):
            m.whoosh(a - 0.15, 0.35, 0.12)
        if sg.get("kind") == "count":
            step = (COUNT_DUR - 0.1) / 3
            for k in range(3):
                m.pop(a + k * step, 0.22, 1600 - k * 200)
            m.riser(a + 0.2, COUNT_DUR - 0.3, 300, 1200, 0.03)
        if sg.get("quiz"):
            m.pop(a + 0.1, 0.1, 700)
            m.pop(a + 0.22, 0.1, 900)
        if sg["id"] == "cta":
            m.ding(a + 0.1, 1318.5, 0.07)
            if V.get("send"):  # v7: 'swoosh' corto cuando aparece el avión de enviar
                m.whoosh(a + 0.8, 0.3, 0.08)
    rv = reveal_t(V, P)
    if rv is not None:  # v9: tic-tac en los 3 últimos segundos antes de la revelación + 'ding' al llegar
        for k in (3, 2, 1):
            if rv - k > 3.0:
                m.pop(rv - k, 0.12, 2000 + 300 * (3 - k))
        m.ding(rv + 0.02, 1760, 0.06)
    ra = rehook_t(V, P)
    if ra is not None:  # v8: riser corto + golpe en el re-gancho
        m.riser(max(0, ra - 0.4), 0.4, 300, 1500, 0.05)
        m.pop(ra, 0.28, 520)
        m.boom(ra, 0.18)
    for sg in P["segs"]:
        if sg.get("quiz"):
            idx = [i for i, s in enumerate(P["segs"]) if s["id"] == sg["id"]][0]
            ra = P["segs"][idx + 2]["a"]
            m.ding(ra + 0.02, 1046.5, 0.12)
            m.ding(ra + 0.14, 1568, 0.12)
            m.boom(ra, 0.18)
    for it in P["caps"].items:
        for (w, hl), tt in zip(it["words"], it["times"]):
            if hl and tt > 0.2:
                m.pop(tt, 0.035, 1200)
    # dron ambiental grave muy suave (sensación de espacio/profundidad)
    tt = np.arange(len(m.buf)) / SR
    drone = (np.sin(2 * np.pi * 55 * tt) * 0.5 + np.sin(2 * np.pi * 82.4 * tt + np.sin(tt * 0.3)) * 0.3) * \
        (0.6 + 0.4 * np.sin(tt * 0.5))
    # v4: ducking del dron bajo la voz (la voz se entiende mejor y el fondo 'respira' en las pausas)
    vo = np.abs(m.buf[:])
    win = int(0.12 * SR)
    env = np.convolve(vo, np.ones(win) / win, mode="same")
    env = env / (env.max() + 1e-9)
    m.buf += drone * V.get("drone", 0.02) * (1.0 - 0.65 * np.clip(env * 4, 0, 1))
    # v10 (31/10): CAMA MUSICAL procedural (ver music_bed) con ducking fuerte bajo la voz
    if V.get("music", 0.05) > 0:
        bed = music_bed(len(m.buf), V, P)
        m.buf += bed * V.get("music", 0.05) * (1.0 - 0.72 * np.clip(env * 4, 0, 1))
    m.boom(0.0, 0.3)
    sfx_apply(m, V, P)
    if extra:
        extra(m, P)
    # v22 (11/11): SILENCIO TOTAL CONTROLADO. V['hush']='id_segmento' (o lista) apaga TODO (música, dron, pops, extra) en la pausa de ese
    # segmento, desde que acaba la voz hasta el corte, con rampas de 0,15 s. Para pruebas que dependen del silencio (GIF que 'suena', escuchar
    # tu propio cuerpo): sin esto la cama musical y los pops de los subtítulos tapaban justo lo que se pide al espectador que note.
    hs = V.get("hush")
    if hs:
        tt2 = np.arange(len(m.buf)) / SR
        g = np.ones(len(m.buf))
        for sid in ([hs] if isinstance(hs, str) else hs):
            sg = [x for x in P["segs"] if x["id"] == sid][0]
            a, b = sg["speech"][1] + 0.08, sg["b"] - 0.05
            g = np.minimum(g, np.clip(np.maximum((a - tt2) / 0.15, (tt2 - b) / 0.15), 0, 1))
        m.buf *= g
    # v6: cola de audio en fundido (los últimos LOOP_DUR s) para que el bucle no dé un 'clic' al reiniciar
    i0, i1 = int((total - LOOP_DUR) * SR), min(len(m.buf), int(total * SR))
    m.buf[i0:i1] *= np.linspace(1, 0, i1 - i0) ** 1.5
    m.buf[i1:] = 0
    raw = path.replace(".wav", "_raw.wav")
    m.write(raw)
    af = ("highpass=f=40," + ("" if V.get("dry", True) else "aecho=0.9:0.9:23|41:0.07|0.045,") + "equalizer=f=3200:t=q:w=1.2:g=3,equalizer=f=250:t=q:w=1:g=-2,"
          "acompressor=threshold=-20dB:ratio=3:attack=5:release=60:makeup=2,"
          "loudnorm=I=-14:TP=-1.5:LRA=9")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", af, "-ar", "44100", path], check=True)
    os.remove(raw)


def _shrink(mp4, limit=45e6):
    """v36 (25/11): los mp4 con grano y degradados salían de 50–90 MB (GitHub avisa >50 y rechaza >100): si pasa de 45 MB se
    recomprime solo con crf 21 (audio copiado), y si aún pasa, crf 24. Antes se hacía a mano después del montaje."""
    import subprocess
    if not os.path.exists(mp4) or os.path.getsize(mp4) <= limit:
        return
    src = mp4[:-4] + ".orig.mp4"; os.replace(mp4, src)
    for crf in (21, 23, 25):            # siempre desde el original (sin pérdidas encadenadas)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-c:v", "libx264", "-crf", str(crf), "-preset", "medium",
                        "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-c:a", "copy", mp4], check=True)
        print(f"  recomprimido crf {crf}: {os.path.getsize(src)/1e6:.0f} → {os.path.getsize(mp4)/1e6:.0f} MB", flush=True)
        if os.path.getsize(mp4) <= limit:
            break
    os.remove(src)


def hook_lint(V):
    """v40 (29/11): CONTROL DEL GANCHO. Black Friday (27/11, gancho de 2 líneas con cifras y %) se hundió a 143 vistas y 46 % de view rate
    frente a 1.300–1.600 de los ganchos cortos con imagen. Avisa (y lo apunta en /tmp/hook_lint.log) si el rótulo del gancho pasa de 7 palabras,
    si lleva más de 2 cifras o '%', o si la frase hablada del gancho tarda en llegar a la pregunta (>16 palabras antes del '?')."""
    import re as _re
    h = [sg for sg in V["segs"] if sg["id"] == "h"]
    if not h:
        return []
    cap = _re.sub(r"[*|]", " ", h[0].get("cap", "")); say = h[0].get("say", "")
    words = [w for w in cap.split() if _re.search(r"\w", w)]
    out = []
    if len(words) > 7:
        out.append(f"rótulo del gancho de {len(words)} palabras (>7)")
    if len(_re.findall(r"\d+", cap)) > 2 or "%" in cap:
        out.append("rótulo del gancho con más de 2 cifras o '%'")
    q = say.split("?")[0] if "?" in say else say
    if len(q.split()) > 16:
        out.append(f"la pregunta hablada llega tras {len(q.split())} palabras (>16)")
    if out:
        msg = f"AVISO GANCHO {V['slug']}: " + "; ".join(out)
        print(msg, flush=True)
        try:
            open("/tmp/hook_lint.log", "a").write(msg + "\n")
        except OSError:
            pass
    return out


def run(V, scene, outdir, preview=None, extra_audio=None):
    P = plan(V)
    hook_lint(V)
    draw_frame = make_frame(V, P, scene)
    print(f"{V['slug']}: {P['total']:.1f}s, {len(P['segs'])} segmentos")
    if preview:
        if preview == "auto":
            preview = [sg["a"] + min(1.6, (sg["b"] - sg["a"]) * 0.7) for sg in P["segs"][:-1]] + [P["total"] - 0.6]
        s = skia.Surface(W, H)
        sc = 0.22
        sheet = skia.Surface(int(W * sc * len(preview)), int(H * sc))
        imgs = []
        for tt in preview:
            with s as cc:
                cc.clear(0xFF000000)
                draw_frame(cc, tt)
            imgs.append(s.makeImageSnapshot())
        with sheet as cc:
            for i, im in enumerate(imgs):
                cc.save(); cc.translate(i * W * sc, 0); cc.scale(sc, sc); cc.drawImage(im, 0, 0); cc.restore()
        out = SCRATCH + f"prev_{V['slug']}.png"
        sheet.makeImageSnapshot().save(out, skia.kPNG)
        print(out)
        return P
    os.makedirs(outdir, exist_ok=True)
    wav = f"{outdir}/{V['slug']}.wav"
    build_audio(V, P, wav, extra_audio)
    render(draw_frame, P["total"], f"{outdir}/{V['slug']}.mp4", wav)
    _shrink(f"{outdir}/{V['slug']}.mp4")
    if os.path.exists(wav):  # v28: no falla si alguien ya limpió los .wav (17/11 se perdió un montaje 3D por esto)
        os.remove(wav)
    return P


# v34 (23/11): CUENTAGOTAS REAL. probe() lee el píxel YA DIBUJADO en el lienzo (con la transformación actual: punch-in, sacudidas),
# así la cifra que sale en pantalla es la medida de verdad del frame, no un texto escrito a mano. eyedropper() dibuja la lupa
# con una muestra ampliada del color leído y su R·G·B. Llamar DESPUÉS de dibujar la imagen que se mide y ANTES de subtítulos.
_PROBE_INFO = None


def probe(c, x, y):
    global _PROBE_INFO
    if _PROBE_INFO is None:
        _PROBE_INFO = skia.ImageInfo.Make(1, 1, skia.ColorType.kRGBA_8888_ColorType, skia.AlphaType.kUnpremul_AlphaType)
    p = c.getTotalMatrix().mapXY(x, y)
    a = np.zeros((1, 1, 4), np.uint8)
    if not c.readPixels(_PROBE_INFO, a, 4, int(round(p.x())), int(round(p.y()))):
        return None
    return tuple(int(v) for v in a[0, 0, :3])


def eyedropper(c, x, y, a=1.0, label_dy=-150, accent=0xFFFFC23A):
    """Mide (x, y) y dibuja: aro en el punto, globo con la muestra ampliada y 'R G B'. Devuelve el RGB medido."""
    rgb = probe(c, x, y)
    if rgb is None or a <= 0:
        return rgb
    r_, g_, b_ = rgb
    c.drawCircle(x, y, 26 * a, stroke(with_alpha(accent, a), 7))
    c.drawCircle(x, y, 5 * a, fill(with_alpha(0xFFFF2D3F, a)))
    bx, by = x, y + label_dy
    c.drawLine(x, y - 26 * a, bx, by + 46, stroke(with_alpha(accent, a), 4))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(bx - 150, by - 58, 300, 116), 26, 26), fill(with_alpha(0xFF000000, .88 * a)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(bx - 136, by - 44, 88, 88), 18, 18), fill(with_alpha(skia.Color(r_, g_, b_), a)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(bx - 136, by - 44, 88, 88), 18, 18), stroke(with_alpha(WHITE, a), 3))
    draw_text(c, f"{r_}·{g_}·{b_}", bx + 46, by + 16, 40, with_alpha(WHITE, a), outline=0)
    return rgb


# v42 (01/12): EMOJI A COLOR en el motor 2D (Noto Color Emoji, OFL; viene en la imagen del sistema). Iconos instantáneos para rankings,
# comparaciones y retos sin dibujar a mano: emoji(c, '🦈', x, y, 220, alpha=1, rot=0). (x, y) = centro.
_EMOJI_TF = None


def emoji(c, ch, x, y, size, alpha=1.0, rot=0.0):
    global _EMOJI_TF
    if _EMOJI_TF is None:
        _EMOJI_TF = skia.Typeface.MakeFromFile("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf")
    f = skia.Font(_EMOJI_TF, 109)
    k = size / 109.0
    w = f.measureText(ch)
    p = skia.Paint(); p.setAlphaf(max(0.0, min(1.0, alpha)))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    c.drawString(ch, -w / 2, 40, f, p)
    c.restore()
