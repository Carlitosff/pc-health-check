"""3803 MITO 3D (estornudo.js): '¿Se te para el corazón cuando estornudas?' → NO. EXPLOTAR (mito del CUERPO en 3D con voto: el de las orejas dio
3 envíos el 29/11). Voz: supertonic:4 (control del A/B de voz).
Fuentes: Cleveland Clinic, 'Does Your Heart Stop When You Sneeze?': 'No, but it momentarily slows down'; 'This change in your chest pressure briefly
compresses your heart'; 'Your heart's rhythm is momentarily thrown off-kilter. But your heart doesn't really stop'; el cardiólogo Kenneth Mayuga, MD:
'we don't see it causing clinically meaningful pauses' y una pausa es 'a pause that lasts at least three seconds'; 'your eyes reflexively close'.
Live Science: 'It keeps beating no matter how hard you sneeze'; el aire sale a 'speeds approaching 100 mph' (≈ 160 km/h, cálculo propio)."""
import sys
sys.path.insert(0, "/home/claude/tiktok/real")
import core as K, v3d_run
from core import W, H, WHITE
GOLD = 0xFFFFC23A; RED = 0xFFFF6A4A; GREEN = 0xFF4ADE80; CYAN = 0xFF8FD0FF
MPH = 100; KMH = MPH * 1.609344
assert 155 < KMH < 165
V = dict(slug="3803_mito_estornudo_corazon", accent=GOLD, drone=0.02, mood="luz", send="MÁNDASELO A QUIEN DICE QUE SE PARA",
         dare=("s1", "MÁNDASELO A QUIEN DICE ESO", 1840), vote=("s2", ("SÍ", "NO"), 1, 1580),
         rehook=("s2", "ESPERA… MIRA EL CORAZÓN"), reveal=("s2", "LA RESPUESTA"),
         sfx=[("s1", 1.05, "click", .25)],
         segs=[
    dict(id="h", who="nar", say="¿Se te para el corazón cuando estornudas? Mira lo que pasa por dentro.",
         cap="¿Se te *PARA EL CORAZÓN*?", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="Al estornudar, el aire te sale por la nariz a casi ciento sesenta kilómetros por hora.",
         cap="Aire a casi *160 km/h*", hold=0.3),
    dict(id="s2", who="nar", cut=True, say="Pero el corazón no se para. La presión del pecho lo aprieta un instante, y el ritmo se descoloca un poco.",
         cap="*NO SE PARA*: | solo se descoloca", hold=0.3),
    dict(id="s3", who="nar", cut=True, say="El cardiólogo Kenneth Mayuga lo explica: una pausa de verdad dura al menos tres segundos, y estornudar no la provoca.",
         cap="Pausa de verdad: | *3 SEGUNDOS*", hold=0.3),
    dict(id="s4", who="nar", cut=True, say="Lo que sí se cierra sin que puedas evitarlo son tus ojos, por puro reflejo.",
         cap="Lo que se cierra: | *TUS OJOS*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Comenta qué dices tú cuando alguien estornuda, y mándaselo a quien todavía cree que el corazón se para.",
         cap="¿Qué dices tú? | *COMENTA*"),
])


def overlay(c, t, P):
    sg = K.seg_at(P, t); sid = sg["id"]; lt = t - sg["a"]; d = sg["b"] - sg["a"]
    if sid == "s1" and lt > 1.3:
        K.pill(c, W / 2, 1450, f"≈ {round(KMH)} km/h", 60, bg=0xEE000000, fg=CYAN, scale=K.ease_back(K.prog(lt, 1.3, 1.6)))
        if lt > 2.4:
            K.tag(c, W / 2, 1840, "LIVE SCIENCE", lt - 2.4, accent=WHITE, size=32)
    if sid == "s3":
        k = K.ease_out(K.prog(lt, 1.2, 4.2))
        K.pill(c, W / 2, 1480, f"PAUSA: {3 * k:.1f} s".replace(".", ","), 56, bg=0xEE000000, fg=GREEN if k > .99 else WHITE)
        if lt > 1.0:
            K.tag(c, W / 2, 1840, "DR. KENNETH MAYUGA · CLEVELAND CLINIC", lt - 1.0, accent=WHITE, size=30)


if __name__ == "__main__":
    if sys.argv[1:] == ["check"]:
        sys.path.insert(0, '/home/claude/tts2'); import check_voice; print(check_voice.check(V['segs']))
    elif sys.argv[1:] == ["dur"]:
        print(round(K.plan(V)["total"], 1), {k: round(v[0], 1) for k, v in K.plan(V)["tl"].items()}); K.hook_lint(V)
    elif len(sys.argv) > 2:
        v3d_run.run3d(V, "estornudo.js", stills=sys.argv[2].split(","))
    else:
        v3d_run.run3d(V, "estornudo.js", overlay=overlay, keep=True)
