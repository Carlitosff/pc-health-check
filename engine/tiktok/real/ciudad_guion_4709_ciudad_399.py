# 09/12 11:30: IGEV01 08/12 = 399 (+20 desde 379, el último N publicado). Día 10 del RETO 10.000. MEJOR DÍA DEL RETO.
# Faltan 9.601 y quedan 23 días (09/12 → 01/01). Ritmo necesario: 418/día.
# La mini-meta de ayer (drones '400', faltan 21) se quedó a UNA: el gancho es exactamente eso, con petición en 2ª persona.
# Novedad visible: FUEGOS ARTIFICIALES por el récord (+20) sobre la ventana 399 DORADA con neón '+20'; drones '399' → '400?'; casilla 9; árbol 74 bolas.
CLOCK = dict(falta="9.601", secs=None, label="23 DÍAS")
NORIA = dict(at=[-6, 5.5], seg="s3", fill=.42)
SNOW = dict(seg="h", ground=True)
HITO = 399
SIGN = dict(lines=["+20", "399"], seg="s1", col="#ffd166", qy=3.1)
DRONES = dict(seg="s3", lines=["399", "400?"], at=[0, 20, 4], w=16)
TREE = dict(seg="cta", at=[-3.2, 10.5], s=1, bulbs=74, old=54, shot=[0.4, 3.4, 15.5, 3.1])
SNOWMAN = dict(seg="cta", at=[-1.9, 13.0], s=.85, sign="23")
ADVENT = dict(seg="s2", day=9, last=31, txt="+20", col=0xFFFFD166, y=860)
FRESH = [dict(idx=398, color="#ffd166", nota="ventana 399, +20 (récord del reto), casilla 9, a una de las 400, 09/12")]
EXTRA = dict(badge="RETO 10.000 · LA CIUDAD", send="MÁNDASELO A UN AMIGO", rehook=("s3", "FALTA SOLO UNA"))
SEGS = [
 dict(id="h", who="nar", say="¿Me ayudas? Nos hemos quedado a una sola ventana de las cuatrocientas.", cap="¿Me *AYUDAS*? Falta *UNA*", hold=.1),
 dict(id="s1", who="nar", cut=True, say="Ayer se encendieron veinte, el mejor día de todo el reto: ya somos trescientos noventa y nueve.", cap="*+20* | el mejor día del reto", hold=.5),
 dict(id="s2", who="nar", cut=True, say="Por eso hoy hay fuegos artificiales, abrimos la casilla nueve, y quedan veintitrés días.", cap="Casilla *9* | quedan *23 DÍAS*", hold=.6),
 dict(id="s3", who="nar", cut=True, say="Los drones ya tienen preparado el cuatrocientos. Solo falta una persona.", cap="Solo falta *UNA*", hold=1.0),
 dict(id="cta", who="nar", cut=True, say="Mándaselo a un amigo, y mañana encendemos la ventana cuatrocientos juntos. ¿Me ayudas?", cap="Mándaselo a *1 AMIGO* | y mañana *400*"),
]
