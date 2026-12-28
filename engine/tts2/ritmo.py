"""Ritmo constante (28/12/2026). Carlos: 'a veces demasiado rápido, a veces demasiado lento, algunas palabras las dice raro'.
Medido en los vídeos del 26 y 28/12: de 4,6 a 8,1 sílabas/s entre frases. Aquí cada frase se genera varias veces, se queda la
toma que mejor entiende Whisper y más cerca está de TARGET, y el resto se corrige con atempo (máx. ±12 %, sin cambiar el tono).
Uso: say(texto, voz) -> (audio float32, sr, informe). voz: 'supertonic:5' o 'piper:<modelo>:<speaker>'."""
import sys, re, difflib, subprocess
sys.path[:0] = ["/home/claude/tts2", "/home/claude/tiktok"]
import numpy as np
import supertonic_tts as S

TARGET = 6.6      # sílabas por segundo, sin contar silencios (la media del vídeo del pescador, el que despegó)
TAKES = 5
PAUSES = {",": 0.20, ";": 0.26, ":": 0.26, "—": 0.20, ".": 0.34, "?": 0.36, "!": 0.32, "…": 0.40}


def syllables(t):
    t = re.sub(r"qu|gu(?=[eiéí])", "k", S.normalize(t).lower())
    n = 0
    for w in re.findall(r"[a-záéíóúüñ]+", t):
        w = re.sub(r"y$", "i", w)
        for g in re.findall(r"[aeiouáéíóúü]+", w):
            n += 1 + sum((a in "aeoáéó" and b in "aeoáéó") or a in "íú" or b in "íú" for a, b in zip(g, g[1:]))
    return max(1, n)


def rate(a, sr, t):
    return syllables(t) / max(.1, (len(a) - sum(e - s for s, e in S._gaps(a, sr, .09))) / sr)


def heard(a, sr, t):
    """Parte del texto que Whisper reconoce (0-1). Sirve para comparar tomas entre sí, no como nota absoluta."""
    import check_voice as C, sherpa_onnx as so
    if C._r is None:
        C._r = so.OfflineRecognizer.from_whisper(encoder=C.BASE + "encoder.int8.onnx", decoder=C.BASE + "decoder.int8.onnx",
                                                 tokens=C.BASE + "tokens.txt", language="es", task="transcribe", num_threads=2)
    s = C._r.create_stream()
    s.accept_waveform(sr, np.concatenate([np.zeros(int(.3 * sr), "float32"), a, np.zeros(int(.5 * sr), "float32")]))
    C._r.decode_stream(s)
    tx = s.result.text.strip()
    hyp = re.sub(r"[-−](?=\d)", " menos ", re.sub(r"\+(?=\s?\d)", " más ", tx))  # Whisper escribe '-250' por 'menos doscientos cincuenta'
    return difflib.SequenceMatcher(None, " ".join(C._norm(t)), " ".join(C._norm(hyp))).ratio(), tx


def _take(text, voice, speed):
    kind, *r = voice.replace("supertonicR:", "supertonic:").split(":")
    if kind == "supertonic":
        import sherpa_onnx as so
        g = so.GenerationConfig(); g.sid, g.num_steps, g.speed = int(r[0]), S.STEPS, speed; g.extra["lang"] = "es"
        o = S._engine().generate(S.mark_pauses(text), g)
        a, sr = np.array(o.samples, "float32"), o.sample_rate
    else:
        import piper_tts as P
        sess, cfg = P.model(r[0]); sr = cfg["audio"]["sample_rate"]
        ph = P.phonemes(text, "es")  # 'es' = castellano, con zeta; las comas se devuelven a mano porque espeak las quita
        parts = [p for p in re.findall(r"[^,;:.?!…]+[,;:.?!…]*", text) if re.search(r"\w", p)]
        ph = " ".join(P.phonemes(p, "es") + p.strip()[-1] * (p.strip()[-1] in ",;:.?!") for p in parts)
        a = P._gen(sess, cfg, ph, int(r[1]), 1 / speed, .6, .7)
    if not len(a):
        raise RuntimeError("sin audio")
    return S._trim(a, sr), sr


def _tempo(a, sr, f):
    p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", f"atempo={f:.4f}",
                        "-f", "f32le", "-"], input=a.astype("float32").tobytes(), stdout=subprocess.PIPE, check=True)
    return np.frombuffer(p.stdout, "float32").copy()


def say(text, voice="supertonic:5", target=TARGET, takes=TAKES):
    out, info, sr = [], [], 44100
    for sent in S._sentences(S.normalize(text)):
        sp, best = 1.05, None
        for _ in range(takes):
            a, sr = _take(sent, voice, sp)
            r = rate(a, sr, sent); h, tx = heard(a, sr, sent)
            score = (1 - h) * 2 + max(0, abs(np.log(target / r)) - .03)
            if best is None or score < best[0]:
                best = (score, a, r, h, tx)
            if score < .06:
                break
            sp = float(np.clip(sp * target / r, .65, 1.6))
        _, a, r, h, tx = best
        f = float(np.clip(target / r, .88, 1.12))
        if abs(f - 1) > .02:
            a = _tempo(a, sr, f)
        old = dict(S.PAUSES); S.PAUSES.update(PAUSES)
        try:
            a, _ = S.stretch_pauses(a, sr, sent)
        finally:
            S.PAUSES.clear(); S.PAUSES.update(old)
        info.append((sent, round(r, 1), round(rate(a, sr, sent), 1), round(h, 2), tx))
        out += [a, np.zeros(int(PAUSES.get(sent[-1], .34) * sr), "float32")]
    return np.concatenate(out[:-1]), sr, info
