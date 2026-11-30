"""Locución local (Kokoro) encajada en los tramos del vídeo + subtítulos y boca sincronizados."""
import hashlib, os, sys, wave
import numpy as np

sys.path.insert(0, "/home/claude/tts")
import kokoro_tts  # noqa: E402
sys.path.insert(0, "/home/claude/tts2")
import piper_tts  # noqa: E402
import supertonic_tts  # noqa: E402
from engine import Captions, SR  # noqa: E402

CACHE = "/home/claude/tiktok/vo_cache"
os.makedirs(CACHE, exist_ok=True)
BASE_SPEED = 1.18
MAX_SPEED = 1.55
VSR = SR  # v8 (04/11): _synth_cached devuelve siempre audio a SR (Supertonic genera a 44,1 kHz; no lo bajamos a 24 kHz)
FALLBACK = "kokoroN:em_alex"
FALLBACK_USED = []
REEL_PAUSES = {",": 0.20, ";": 0.26, ":": 0.26, "—": 0.20, ".": 0.34, "?": 0.36, "!": 0.32, "…": 0.40}  # textos que no pudo generar Supertonic: la tarea diaria debe avisar a Carlos si no está vacío


def _synth_cached(text, voice, speed):
    key = hashlib.md5(f"v8|{text}|{voice}|{speed:.3f}".encode()).hexdigest()[:16]
    path = f"{CACHE}/{key}.npy"
    if os.path.exists(path):
        return np.load(path)
    native_sr = 24000
    if voice.startswith("supertonic:") or voice.startswith("supertonicR:"):  # v8 (04/11, elegida por Carlos: voz 5, sid 4, con más pausas)
        # v41 (30/11, A/B de voz del reto 10k): 'supertonicR:<sid>' = RITMO REEL: mismas pausas en comas y puntos pero más cortas
        # (coma 0,20 s, punto 0,34 s) para sonar a narrador de reels y no a audiolibro. 'supertonic:<sid>' sigue igual.
        saved = dict(supertonic_tts.PAUSES)
        if voice.startswith("supertonicR:"):
            supertonic_tts.PAUSES.update(REEL_PAUSES)
        try:
            a, native_sr, rep = supertonic_tts.synth(text, speed=speed, sid=int(voice.split(":")[1]))
            print("  pausas:", rep)
            a = _polish(a / (np.abs(a).max() + 1e-9) * 0.9, native_sr)
        except Exception as e:  # sin voz no hay vídeo: respaldo a Kokoro y queda anotado
            print(f"  AVISO: Supertonic falló ({e!r}); uso {FALLBACK} para: {text[:60]}")
            FALLBACK_USED.append(text)
            a, _ = kokoro_tts.synth_natural(text, voice=FALLBACK.split(":", 1)[1], speed=1.08)
            a = _polish(a / (np.abs(a).max() + 1e-9) * 0.9)
            native_sr = 24000
        finally:
            supertonic_tts.PAUSES.clear(); supertonic_tts.PAUSES.update(saved)
    elif voice.startswith("kokoroN:"):  # v6 (01/11 noche, elegida por Carlos: muestra D = em_alex, modelo fp32, frase entera)
        a, _ = kokoro_tts.synth_natural(text, voice=voice.split(":", 1)[1], speed=speed)
        a = _polish(a / (np.abs(a).max() + 1e-9) * 0.9)
    elif voice.startswith("kokoroP:"):  # v5: Kokoro em_santa con pausas reales en comas y puntos
        a, _ = kokoro_tts.synth_paced(text, voice=voice.split(":")[1], speed=speed)
        a = a / (np.abs(a).max() + 1e-9) * 0.9
    elif voice.startswith("piperS:"):  # v4: síntesis por frase completa (entonación natural)
        _, name, sid = voice.split(":")
        y, sr = piper_tts.synth_sentences(text, name, int(sid), speed)
        n = int(len(y) * 24000 / sr)
        a = np.interp(np.linspace(0, len(y) - 1, n), np.arange(len(y)), y).astype(np.float32)
        a = a / (np.abs(a).max() + 1e-9) * 0.9
    elif voice.startswith("piper:"):
        # voz Piper (locutor real): "piper:<modelo>:<speaker>" -> remuestreo a 24 kHz
        _, name, sid = voice.split(":")
        y, sr = piper_tts.synth(text, name, int(sid), speed)
        n = int(len(y) * 24000 / sr)
        a = np.interp(np.linspace(0, len(y) - 1, n), np.arange(len(y)), y).astype(np.float32)
        a = a / (np.abs(a).max() + 1e-9) * 0.9
    else:
        a, _ = kokoro_tts.synth(text, voice=voice, speed=speed)
        a = a.astype(np.float32)
    # recortar silencios de los extremos
    thr = 0.01
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx):
        a = a[max(0, idx[0] - int(0.025 * native_sr)): idx[-1] + int(0.05 * native_sr)]
    if native_sr != VSR:
        a = _resample(a, native_sr, VSR).astype(np.float32)
    np.save(path, a)
    return a


def _polish(a, sr=24000):
    """Misma cadena que las muestras que escuchó Carlos: paso alto 70 Hz, +2 dB de cuerpo a 180 Hz, −2 dB de
    sibilancia a 6,5 kHz y compresión suave 2,5:1 (voz más presente y menos 'leída')."""
    import subprocess, tempfile
    with tempfile.TemporaryDirectory() as d:
        i, o = f"{d}/i.f32", f"{d}/o.f32"
        a.astype(np.float32).tofile(i)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", i, "-af",
                        "highpass=f=70,equalizer=f=180:t=q:w=1:g=2,equalizer=f=6500:t=q:w=2:g=-2,"
                        "acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120", "-f", "f32le", o], check=True)
        b = np.fromfile(o, dtype=np.float32)
    return b / (np.abs(b).max() + 1e-9) * 0.9


def speech_warp(aud, sr=None):
    """Convierte fracción de texto (0..1) en segundos reales saltando los silencios, para que los subtítulos no se
    adelanten al alargar las pausas."""
    sr = sr or VSR
    hop = max(1, int(0.01 * sr))
    n = len(aud) // hop
    if n == 0:
        return lambda f: 0.0
    rms = np.sqrt(np.mean(aud[: n * hop].reshape(n, hop) ** 2, axis=1))
    voiced = rms > max(0.012, 0.05 * np.percentile(rms, 95))
    cum = np.cumsum(voiced) / max(1, voiced.sum())
    return lambda f: float(np.searchsorted(cum, f)) * hop / sr


def _resample(a, sr_in=VSR, sr_out=SR):
    if sr_in == sr_out:
        return a
    n = int(len(a) * sr_out / sr_in)
    x = np.linspace(0, len(a) - 1, n)
    return np.interp(x, np.arange(len(a)), a)


def build(lines, voice="em_alex", lead=0.05):
    """lines: (inicio, fin, subtitulo_con_|, texto_hablado).

    Devuelve (vo_44k, captions, envelope_fn, word_times)."""
    total = max(b for (_, b, _, _) in lines) + 1
    vo = np.zeros(int(total * SR))
    items = []
    report = []
    for (a, b, cap, spoken) in lines:
        slot = b - a - lead - 0.12
        speed = BASE_SPEED
        aud = _synth_cached(spoken, voice, speed)
        d = len(aud) / VSR
        if d > slot:
            speed = min(MAX_SPEED, speed * d / slot * 1.02)
            aud = _synth_cached(spoken, voice, speed)
            d = len(aud) / VSR
        report.append((spoken, round(speed, 2), round(d, 2), round(slot, 2)))
        start = a + lead
        sig = _resample(aud)
        i = int(start * SR)
        j = min(len(vo), i + len(sig))
        vo[i:j] += sig[: j - i]
        # subtítulos: trozos separados por |, tiempos por proporción de caracteres
        chunks = [c.strip() for c in cap.split("|") if c.strip()]
        allw = []
        for ci, ch in enumerate(chunks):
            for w in ch.split():
                allw.append((ci, w))
        tot_chars = sum(len(w.strip("*")) + 1 for _, w in allw)
        acc = 0
        times = []
        for _, w in allw:
            times.append(start + d * acc / tot_chars)
            acc += len(w.strip("*")) + 1
        # cada trozo se ve desde su primera palabra hasta la primera del siguiente (o fin del tramo)
        k = 0
        for ci, ch in enumerate(chunks):
            n = len(ch.split())
            t_in = times[k] - 0.08
            t_out = times[k + n] - 0.04 if k + n < len(times) else b
            items.append((max(a, t_in) if ci else a, t_out, ch, [tt for tt in times[k:k + n]]))
            k += n
    caps = Captions([(x[0], x[1], x[2]) for x in items], y=400, size=86)
    # sustituir tiempos de palabra por los reales de la locución
    for it, x in zip(caps.items, items):
        it["times"] = x[3][: len(it["words"])]
        while len(it["times"]) < len(it["words"]):
            it["times"].append(it["times"][-1] if it["times"] else it["a"])
    # envolvente para mover la boca
    hop = SR // 60
    rms = np.sqrt(np.convolve(vo ** 2, np.ones(hop) / hop, mode="same"))[::hop]
    rms = rms / (np.percentile(rms[rms > 1e-4], 95) + 1e-9) if np.any(rms > 1e-4) else rms

    def env(t):
        i = int(t * 60)
        if 0 <= i < len(rms):
            v = rms[i]
            return float(min(1.0, max(0.0, (v - 0.08) * 1.4)))
        return 0.0

    for r in report:
        print(f"  speed {r[1]:.2f}  {r[2]:.2f}s/{r[3]:.2f}s  {r[0]}")
    return vo, caps, env


def word_time(caps, word):
    for it in caps.items:
        for (w, _), tt in zip(it["words"], it["times"]):
            if word.lower() in w.lower():
                return tt
    return None
