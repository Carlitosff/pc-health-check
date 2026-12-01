"""3901 MITO 3D (azucar.js): '¿El azúcar pone a los niños como locos?' → NO. EXPLOTAR (mito del CUERPO en 3D con voto: el formato con más
envíos/1.000 de los últimos 7 días junto a la serie: orejas 2,4/1.000). Gancho de Navidad (turrón, fiestas) para mandárselo a padres y abuelos.
VOZ NUEVA del A/B (core.VOICES_NEW).
Fuentes: Wolraich, Wilson y White, 'The effect of sugar on behavior or cognition in children. A meta-analysis', JAMA 1995 Nov; 274(20):1617-21
(PubMed 7474248): 'Sixteen reports met the inclusion criteria for a total of 23 within-subject design studies'; 'sugar does not affect the behavior
or cognitive performance of children'. Hoover y Milich, 'Effects of Sugar Ingestion Expectancies on Mother-Child Interactions' (1994,
doi 10.1007/BF02168088; UKnowledge): 'thirty-five 5- to 7-year-old boys reported by their mothers to be behaviorally sugar sensitive'; 'mothers were
told their children had received a large dose of sugar'; 'all children actually received the placebo (aspartame)'; 'Mothers in the sugar expectancy
condition rated their children as significantly more hyperactive'; 'maintaining physical closeness'."""
import sys
sys.path.insert(0, "/home/claude/tiktok/real")
import skia
import core as K, v3d_run
from core import W, H, WHITE
GOLD = 0xFFFFC23A; RED = 0xFFFF6A4A; GREEN = 0xFF4ADE80; CYAN = 0xFF8FD0FF
STUDIES, MOMS = 23, 35
V = dict(slug="3901_mito_azucar_ninos", accent=GOLD, drone=0.02, mood="luz", voices=K.VOICES_NEW,
         send="MÁNDASELO A QUIEN NO DEJA COMER TURRÓN", dare=("s1", "MÁNDASELO A TU MADRE", 1840),
         vote=("s2", ("SÍ", "NO"), 1, 1580), rehook=("s3", "ESPERA… LO MÁS LOCO"), reveal=("s2", "LA RESPUESTA"),
         sfx=[("s3", "e0.2", "bell", .18)],
         segs=[
    dict(id="h", who="nar", say="¿El azúcar pone a los niños como locos? Mira esta fiesta.",
         cap="¿El azúcar los *VUELVE LOCOS*?", hold=0.2),
    dict(id="s1", who="nar", cut=True, say="En mil novecientos noventa y cinco se juntaron veintitrés experimentos, en los que unos niños tomaban azúcar y otros un placebo.",
         cap="*23* experimentos: | azúcar o *PLACEBO*", hold=0.25),
    dict(id="s2", who="nar", cut=True, say="Resultado: el azúcar no cambió ni su conducta ni su atención.",
         cap="*NO* cambió | su conducta", hold=0.3),
    dict(id="s3", who="nar", cut=True, say="Pero lo mejor: a treinta y cinco madres les dijeron que su hijo había tomado mucho azúcar, y era mentira, era un placebo.",
         cap="Les *MINTIERON*: | era *PLACEBO*", hold=0.25),
    dict(id="s4", who="nar", cut=True, say="Y aun así, esas madres vieron a sus hijos mucho más nerviosos, y los vigilaban más de cerca.",
         cap="Los vieron | *MÁS NERVIOSOS*", hold=0.3),
    dict(id="cta", who="nar", cut=True, say="Mándaselo a quien no deja a los niños comer turrón, y comenta si tú te lo creías.",
         cap="¿Te lo creías? | *COMENTA*"),
])


def overlay(c, t, P):
    sg = K.seg_at(P, t); sid = sg["id"]; lt = t - sg["a"]; d = sg["b"] - sg["a"]
    if sid == "s1" and lt > 1.6:
        K.pill(c, W / 2, 1450, f"{STUDIES} EXPERIMENTOS", 56, bg=0xEE000000, fg=GOLD, scale=K.ease_back(K.prog(lt, 1.6, 1.9)))
        if lt > 2.6:
            K.tag(c, W / 2, 1840, "WOLRAICH Y COL. · JAMA · 1995", lt - 2.6, accent=WHITE, size=32)
    if sid == "s2":
        # dos barras iguales: conducta con azúcar = con placebo
        k = K.ease_out(K.prog(lt, .4, 1.8))
        for i, (lab, col) in enumerate((("AZÚCAR", WHITE), ("PLACEBO", CYAN))):
            x = W / 2 - 170 + i * 340; h = 280 * k
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 90, 1300 - h, 180, h), 18, 18), K.fill(col))
            K.draw_text(c, lab, x, 1350, 40, WHITE)
        if lt > 2.0:
            K.pill(c, W / 2, 920, "MISMA CONDUCTA", 52, bg=GREEN, fg=0xFF10131F, scale=K.ease_back(K.prog(lt, 2.0, 2.3)))
    if sid == "s3" and lt > 1.5:
        K.pill(c, W / 2, 1450, f"{MOMS} MADRES", 56, bg=0xEE000000, fg=GOLD, scale=K.ease_back(K.prog(lt, 1.5, 1.8)))
        if lt > d * .62:
            K.pill(c, W / 2, 1300, "TOMÓ: PLACEBO", 52, bg=CYAN, fg=0xFF10131F, scale=K.ease_back(K.prog(lt, d * .62, d * .62 + .3)))
            K.tag(c, W / 2, 1840, "HOOVER Y MILICH · 1994", lt - d * .62, accent=WHITE, size=32)
    if sid == "s4":
        k = K.ease_out(K.prog(lt, .5, d * .7))
        x0, w = 190, W - 380
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, 1430, w, 34), 17, 17), K.fill(0xAA000000))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, 1430, w * (.25 + .7 * k), 34), 17, 17), K.fill(RED))
        K.draw_text(c, "«NERVIOSO», SEGÚN SU MADRE", W / 2, 1400, 40, WHITE)
        K.pill(c, W / 2, 1530, "EL NIÑO: IGUAL", 44, bg=0xEE000000, fg=GREEN)


if __name__ == "__main__":
    vo = V["voices"]["nar"]
    if sys.argv[1:] == ["check"]:
        sys.path.insert(0, '/home/claude/tts2'); import check_voice; print(check_voice.check(V['segs'], speed=vo[1], voice=vo[0]))
    elif sys.argv[1:] == ["dur"]:
        print(round(K.plan(V)["total"], 1), {k: round(v[0], 1) for k, v in K.plan(V)["tl"].items()}); K.hook_lint(V)
    elif len(sys.argv) > 2:
        v3d_run.run3d(V, "azucar.js", stills=sys.argv[2].split(","))
    else:
        v3d_run.run3d(V, "azucar.js", overlay=overlay, keep=True)
