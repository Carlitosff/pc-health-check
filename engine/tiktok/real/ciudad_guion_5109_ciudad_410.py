# 13/12 11:30: IGEV01 12/12 = 410 (+3 desde 407, el último N publicado). Día 14 del RETO 10.000.
# SEGUNDO DESEO CUMPLIDO: ayer se pidió 'llegar a 410' (faltaban 3) y se llegó → se cobra con cartel y foco.
# Faltan 9.590 y quedan 19 días (13/12 → 01/01). Ritmo necesario: 505/día.
# Novedad visible: ESTA NOCHE es el máximo de las Gemínidas (IGN: máximo 14/12 ~15 h) → lluvia de meteoros más densa todo el vídeo
#   + cartel verde '410 ¡SÍ!'. Nuevo deseo pequeño (patrón deseo → se cumple → se cobra): '415?' (+5). Casilla 13. Muñeco '19'.
CLOCK = dict(falta="9.590", secs=None, label="19 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
METEORS = dict(seg="h", until="cta", n=60, size=3.0, gap=0.3)
SIGN = dict(lines=["410", "¡SÍ!"], seg="s1", col="#4ade80", qy=3.1)
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=85, old=82, shot=[0.4, 3.4, 15.5, 3.1])
DRONES = dict(seg="s3", lines=["410", "415?"], at=[0, 20, 4], w=16)
SNOWMAN = dict(seg="cta", at=[-1.9, 13.0], s=.85, sign="19")
ADVENT = dict(seg="s2", day=13, last=31, txt="410", col=0xFF4ADE80, y=860)
FRESH = [dict(idx=409, color="#22d3ee", nota="ventana 410, segundo deseo cumplido, +3, casilla 13, 13/12 (noche de Gemínidas)")]
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=("s3", "DESEO: 415"))
SEGS = [
 dict(id="h", who="nar", say="¿Me ayudas a pedir un deseo esta noche? Porque el de ayer, también se cumplió.", cap="El deseo de ayer *TAMBIÉN SE CUMPLIÓ*", hold=.1),
 dict(id="s1", who="nar", cut=True, say="Pedimos llegar a cuatrocientos diez, y mira: ya estamos en cuatrocientos diez.", cap="Ya somos *410*", hold=.5),
 dict(id="s2", who="nar", cut=True, say="Y esta noche es la mejor de las Gemínidas, una de las noches con más estrellas fugaces del año.", cap="Esta noche: *GEMÍNIDAS*", hold=.6),
 dict(id="s3", who="nar", cut=True, say="Así que mi deseo para la primera que vea es llegar a cuatrocientos quince. Faltan cinco.", cap="Deseo: *415* | faltan *5*", hold=1.0),
 dict(id="cta", who="nar", cut=True, say="Si se lo mandas a un amigo, se cumple seguro. Quedan diecinueve días para Nochevieja.", cap="Mándaselo a *1 AMIGO* | quedan *19 DÍAS*"),
]
