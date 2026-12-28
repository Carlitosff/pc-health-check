"""Locuta un guion con Chatterbox es-ES. Lo llama base/voz.py con el python de /home/claude/cb/venv.
Uso: python locutar.py guion.json salida.npz [viva|calma]. Cada línea se genera entera, hasta TAKES tomas; Whisper elige."""
import sys, json, time
sys.path[:0] = ["/home/claude/cb", "/home/claude/tts2"]
import numpy as np, torch, cbx, ritmo as R
import supertonic_tts as S

TAKES, EXAG, CFG, TEMP, GAP = 3, .5, .5, .8, .42  # los ajustes de la demo oficial, que es la que le gustó a Carlos


def tidy(a, sr):
    a = S._trim(a, sr)
    out, cur = [], 0
    for s, e in S._gaps(a, sr, GAP):  # silencios internos de más de GAP: se recortan por el centro
        k = int(GAP * sr / 2); out.append(a[cur:s + k]); cur = e - k
    return np.concatenate(out + [a[cur:]])


def take(m, text, seed):
    torch.manual_seed(seed)
    return m.generate(text, language_id="es", exaggeration=EXAG, cfg_weight=CFG, temperature=TEMP)[0].float().numpy()


def main(guion, out, ref="viva"):
    m = cbx.load(f"/home/claude/cb/conds_{ref}.pt"); sr = m.sr; res = {}; info = []; t0 = time.time()
    for k, s, _ in json.load(open(guion)):
        txt = S.normalize(s).replace("wombat", "uómbat"); best = None
        for n in range(TAKES if time.time() - t0 < 330 else 1):  # tope de tiempo: que no pase de ~8 min
            a = tidy(take(m, txt, 100 * n + 7), sr); r = R.rate(a, sr, txt); h, tx = R.heard(a, sr, txt)
            dev = abs(np.log(R.TARGET / r)); sc = (1 - h) * 2 + max(0, dev - .12)
            if best is None or sc < best[0]:
                best = (sc, a, r, h, tx, n)
            if h >= .93 and dev < .2:
                break
        _, a, r, h, tx, n = best
        f = float(np.clip(R.TARGET / r, .9, 1.15))
        if abs(f - 1) > .03:
            a = R._tempo(a, sr, f)
        res[k] = a.astype("float32"); info.append((s, round(r, 1), round(R.rate(a, sr, txt), 1), round(h, 2), tx, n + 1))
        print("TOMA", info[-1], flush=True)
    np.savez(out, sr=sr, info=json.dumps(info, ensure_ascii=False), **{"k_" + k: v for k, v in res.items()})
    print("LISTO %.0fs" % (time.time() - t0))


main(*sys.argv[1:])
