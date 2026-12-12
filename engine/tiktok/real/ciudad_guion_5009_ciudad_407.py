# 12/12 11:30: IGEV01 11/12 = 407 (+1 desde 406, el último N publicado). Día 13 del RETO 10.000.
# PROMESA CUMPLIDA: el deseo de ayer ('que mañana se encienda UNA ventana, la 407') se cumplió → se enseña con el foco y cartel.
# Faltan 9.593 y quedan 20 días (12/12 → 01/01). Ritmo necesario: 480/día.
# Novedad visible: cartel de neón 'DESEO ✓' sobre la ventana 407 (rosa) + estrellas fugaces (Gemínidas: máximo la noche del 13 al 14, IGN).
# Mini-meta alcanzable: '410?' (+3). Casilla 12. Muñeco '20'.
CLOCK = dict(falta="9.593", secs=None, label="20 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
METEORS = dict(seg="h", until="cta", n=40, size=2.8, gap=0.4)
SIGN = dict(lines=["407", "¡SÍ!"], seg="s1", col="#f472b6", qy=3.1)
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=82, old=81, shot=[0.4, 3.4, 15.5, 3.1])
DRONES = dict(seg="s3", lines=["407", "410?"], at=[0, 20, 4], w=16)
SNOWMAN = dict(seg="cta", at=[-1.9, 13.0], s=.85, sign="20")
ADVENT = dict(seg="s2", day=12, last=31, txt="407", col=0xFFF472B6, y=860)
FRESH = [dict(idx=406, color="#f472b6", nota="ventana 407, el deseo cumplido, +1, casilla 12, 12/12")]
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=("s3", "NUEVO DESEO: 410"))
SEGS = [
 dict(id="h", who="nar", say="¿Me ayudas con otro deseo? Porque el de ayer, se cumplió.", cap="El deseo de ayer *SE CUMPLIÓ*", hold=.1),
 dict(id="s1", who="nar", cut=True, say="Pedí una sola ventana, y mira: la cuatrocientos siete ya está encendida.", cap="La *407* ya brilla", hold=.5),
 dict(id="s2", who="nar", cut=True, say="Mañana por la noche llega el máximo de las Gemínidas, con muchísimas estrellas fugaces.", cap="Mañana: máximo de las *GEMÍNIDAS*", hold=.6),
 dict(id="s3", who="nar", cut=True, say="Así que pido algo un poco más grande: llegar a cuatrocientos diez. Solo faltan tres.", cap="Nuevo deseo: *410* | faltan *3*", hold=1.0),
 dict(id="cta", who="nar", cut=True, say="Si se lo mandas a un amigo, lo conseguimos seguro. Quedan veinte días para Nochevieja.", cap="Mándaselo a *1 AMIGO* | quedan *20 DÍAS*"),
]
