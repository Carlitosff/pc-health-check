# Videosparadormir: producción diaria automática (v4 · desde 30/11/2026: RETO 10.000 ANTES DEL 1 DE ENERO)

> **MANDA SOBRE TODO LO DE ABAJO (prompt de Carlos del 29/11, aplicado desde el 30/11):**
> - **Objetivo:** 10.000 seguidores antes del 01/01/2027 (punto de partida 325 el 29/11). Hace falta ~300/día: solo llega con 1–2 reels de 300k+. El trabajo ya NO es sacar 4 vídeos correctos: es hacer APUESTAS GRANDES.
> - **Métrica que manda:** envíos por 1.000 de alcance y seguidores ganados por día; después tiempo medio y guardados. Las vistas solas no valen.
> - **Mezcla diaria (sustituye a la tabla fija de la sección 4):** 2 EXPLOTAR (el formato con más envíos/1.000 y seguidores de los últimos 7 días, mejorado) + 2 EXPLORAR (formatos NO publicados en los últimos 7 días, rotando: storytime real con giro, noticia/dato de la semana con fuente y fecha, top 5 con el nº 1 al final, comparación de escala, '¿qué harías tú?', experimento con el espectador, POV, misterio, Navidad y calendario: Lotería 22/12, uvas, inocentadas 28/12, Reyes). Nada de plantilla fija. La serie '¿Y si…?' solo sigue si está entre las 2 que más envíos dan y con cliffhanger real.
> - **Filtro de tema:** ¿a quién CONCRETO se lo mandaría alguien ('a mi madre', 'a mi amigo que…')? Si no hay nadie, fuera.
> - **Estructura:** gancho en 1 s, promesa clara, re-gancho a mitad, final que obligue a comentar o reenviar. **20–35 s.** CTA siempre concreto: 'mándaselo a quien…', 'comenta X', 'sígueme: la parte 2 sale mañana'. Nunca likes genéricos.
> - **Estilo visual variado:** 3D de bloques, motor 2D, imágenes con movimiento, mapas/gráficos, y MONIGOTES otra vez como una opción más (Carlos 29/11; no todos los días). Movimiento constante y gancho visual en el frame 0.
> - **VOZ (veredicto del A/B, 04/12):** gana la voz nueva `supertonicR:5` (Supertonic 3 sid 5, ritmo reel: coma 0,20 s, punto 0,34 s): +1,5 s de tiempo medio y −3 puntos de skip en 5 días; en envíos, empate. Desde el 04/12 es `core.VOICES` (la anterior queda en `core.VOICES_ST4`). No rompe el techo por sí sola. Chatterbox/F5-TTS/XTTS siguen sin poder bajarse (Hugging Face 403): si Carlos permite huggingface.co, nuevo A/B contra esta. Si Carlos elige voz, manda lo suyo. `check_voice.check(segs, speed, voice=...)` antes de cada render. Higgsfield y voces de pago prohibidas sin autorización expresa.
> - **CIUDAD = MARCADOR DEL RETO, TODOS LOS DÍAS (sustituye a 'solo si crece'):** `python3 real/ciudad3d.py <antes> <ahora> <slug> --goal=10000` (la geometría sigue con capacidad 1.000, `CIUDAD_CAP`; `--goal` cambia la meta que se enseña). Si baja, las ventanas se apagan en s1 y se dice tal cual. Cada edición: faltan X, quedan Y días, algo nuevo y visible, y una petición concreta ('si cada uno se lo manda a 1 amigo…'). Panel: `CLOCK=dict(falta='9.675', secs=None, label='32 DÍAS')`. Reto público anunciado el 30/11: 'si llegamos, en Nochevieja se enciende la ciudad entera'. Sin premios ni sorteos salvo que Carlos defina premio y bases.
> - **Horario:** 10:00 vídeo · 11:30 CIUDAD · 13:00 vídeo · 17:30 vídeo · 20:30 vídeo (el prompt); el mejor de exploración a las 13:00 o en la última franja. `getBestTimeToPostByNetwork` del 30/11: lunes 10–12 h ≈5.000–5.500, 18 h 4.206, 19 h 3.533, 20 h 2.455 → la última franja va a las 19:30 mientras los datos sigan así (revisar cada lunes).
> - **Lunes:** veredicto semanal con números a Carlos (formatos que se quedan y que se matan) y si el ritmo hace realista los 10.000; si no, decirlo sin maquillar y proponer el siguiente hito.

> **AVISO 16/12 (motor v57):** NUEVO RÉCORD: SUPERLUNA DE NOCHEBUENA = 33 envíos y 12 guardados en 1.408 de alcance (23,4/1k). La NOTICIA ÚTIL CON PLAN es el formato nº 1 siempre que el evento sea NUEVO y el destinatario sea emocional o de plan ('a quien no vas a tener en la mesa'). CRUCE DE FRANJAS en marcha: 10:00 y 17:30 llevaban siempre EXPLOTAR y 13:00/19:30 siempre EXPLORAR (138–270 de alcance); alterna explorar/explotar entre franjas unos días antes de matar formatos por alcance. Tonos puros: `tone_hook()` en `dia_20261216.py`, máximo 14 kHz (a 64 kbps ya se pierden 12,5 y 14). `SLEIGH=dict(seg='s2', y=24.6, z=-18, span=27, dur=6.4, n=3, s=1.25)` = trineo (combina con SUPERMOON). El 🕶 NO vale para eclipses (las gafas de sol no protegen): usa `corona()` pequeña. El 📅 enseña '17 de julio': dibuja la hoja a mano.

> **AVISO 15/12 (motor v56):** 14/12 = PRIMERA BAJADA del reto (413 → 411): se dice tal cual en la ciudad ('también te enseño los días malos'). La 3.ª Gemínidas seguida cayó a 238 de alcance y 1 envío: la NOTICIA ÚTIL CON PLAN funciona con un evento NUEVO, no repitiendo el mismo tres días. Hoy se prueba el siguiente evento, SUPERLUNA DE NOCHEBUENA (no se repite en 24/12 hasta 2045), con motivo para seguir ('el 23 te aviso de la hora'): PROMESA OBLIGATORIA para el 23/12 (Luna sale el 24/12 en Madrid 18:19, Barcelona 17:50, Sevilla 18:40, A Coruña 18:27, Las Palmas 18:48 hora canaria; este-noreste). Nuevo: `moon_disc()` (Luna NASA), `magic_grid()` (truco de paridad con `_verify()` exhaustivo), `bro()`, `parcel()`, `cat()`, `human()`, `tube()` en `dia_20261215.py`; `SUPERMOON=dict(...)` en el guion de la ciudad (con DRONES en s3 la Luna se atenúa sola).

> **AVISO 14/12 (motor v55, VEREDICTO SEMANAL 2):** 07–13/12: 377 → 413 (+36, 5,1/día) frente a 533/día necesarios: los 10.000 NO son realistas; hito honesto propuesto a Carlos: 500 antes de Nochevieja (la ciudad sigue contando hacia 10.000 mientras no diga otra cosa). RÉCORD: Gemínidas 'esta noche' = 22 envíos y 7 guardados en 1.177 de alcance (18,7/1k) con solo 9,6 s de tiempo medio → la NOTICIA ÚTIL CON PLAN (evento con fecha cercana + qué hacer + destinatario concreto) es el formato nº 1; pero +3 seguidores: hay que darle motivo para SEGUIR ('sígueme: te aviso del siguiente plan'). SE MATAN: top 5 de animales, 'explicar el truco', calendario sin plan. Memoria cerrada con el NIVEL FINAL (sostiene alcance, 0 envíos). Nuevo: `radar()`, `sun_arc()`, `news_ad()` en `dia_20261214.py`. Best time 14/12 sin cambios.

> **AVISO 13/12 (motor v54):** 12/12 = +3 (410) y el 2.º deseo de la ciudad se cumplió (190 → 379 → 857 de alcance con 'deseo pequeño → se cumple → se cobra'). RÉCORD DE ENVÍOS: la NOTICIA ÚTIL CON PLAN (Gemínidas 'mañana por la noche', CTA 'mándaselo a la persona con la que la verías') = 6 envíos en 436 de alcance (13,8/1k) pese a 6,2 s de tiempo medio. Patrón a explotar: evento real cercano + plan para hacer con alguien + destinatario concreto (próximos: solsticio 21/12, Lotería 22/12 SIN cifras, Nochebuena, uvas 31/12, Reyes). EXPLOTAR = noticia útil con plan + TEST DE MEMORIA (prometido NIVEL 6 el 14/12). TOP 5 DE ANIMALES en descanso (196 de alcance el 12/12, 6 días seguidos). Nuevo: `sol_clock()` y `checklist()` en `dia_20261213.py`; campanadas al ritmo real con `sfx` numérico.

> **AVISO 12/12 (motor v53):** 11/12 = +1 (407) y 0 envíos en los 5 reels. La CIUDAD con '¿me ayudas con un DESEO?' + evento visible subió de 190 a 379 de alcance y el deseo se cumplió: patrón 'deseo pequeño → se cumple → se cobra al día siguiente y se pide otro'. EXPLOTAR = TOP 5 DE ANIMALES (18,9 s de tiempo medio) + QUIZZES POR NIVELES (memoria; ADIVINA EL PAÍS 1.247 de alcance pasa a serie). MATADO: lotería con cifras (138). Prometido para el 13/12: MEMORIA NIVEL 5 y EXPLICAR EL TRUCO DE LAS CARTAS (5004). Nuevo: `card()`/`suit_path()` (la fuente NO trae ♠♣♦) y `meteor_sky()` en `dia_20261212.py`.

> **AVISO 11/12 (motor v52):** 10/12 = +0 (406) y la CIUDAD hundida dos días (390 → 190 de alcance, 51 % view rate): ni el logro ('la 400 ya brilla') ni la cifra enganchan como gancho; hoy se prueba '¿Me ayudas con un DESEO?' + evento visible (`METEORS`, estrellas fugaces). EXPLOTAR = TOP 5 DE ANIMALES + TEST DE MEMORIA (serie por niveles; prometido NIVEL 4 el 12/12). MATADO: ilusión de fijar la vista 15 s. Nuevo: `country_shape()` (siluetas reales Natural Earth en `real/siluetas.json`) → formato ADIVINA EL PAÍS. Banderas emoji NO se pintan (salen letras): no usarlas.

> **AVISO 10/12 (motor v51):** la 400 se cruzó (399 → 406, +7) pero la CIUDAD 'falta UNA' cayó a 390 de alcance: el '¿Me ayudas?' + mini-meta no basta solo (el 08/12 coincidió con un día alto de toda la cuenta). Se mantiene y se mide. El TEST DE MEMORIA (6 comentarios, 16,1 s) pasa a SERIE POR NIVELES con `memory_board2()` (tablero genérico): prometido el NIVEL 3 el 11/12. MATADO: cronómetro 10,00 (244 de alcance, 45 % view rate: gancho que pide instrucciones). En descanso: '¿qué harías?' (3 días con 0 envíos). Nuevo para ilusiones en directo: `spiral_field()` (espiral rotatoria por numpy, con `steady=True`).

> **AVISO 09/12 (motor v50):** 08/12 = RÉCORD del reto (+20, 379 → 399) con la CIUDAD '¿Me ayudas?' + MINI-META CERCANA visible ('faltan 21 para 400': 1.310 de alcance frente a 182 el día anterior). REGLA: cada ciudad lleva una mini-meta alcanzable en 1–2 días (próximo centenar o '+N') además del 10.000. Con `HITO=N` hay fuegos artificiales sobre la ventana N (ya no los tapa la noria; `ADVENT.y=860`). Formatos nuevos a medir: TEST DE MEMORIA (`memory_board`) y PARA EL CRONÓMETRO EN 10,00 (`chrono`), en `dia_20261209.py`. Hugging Face sigue sin conexión: voz supertonicR:5.

> **AVISO 08/12 (motor v49):** la CIUDAD abre SIEMPRE con '¿Me ayudas…?' (las dos que abrieron con afirmación o '¿Ves…?' cayeron a 253 y 182 de alcance); hoy añade la mini-meta visible del siguiente centenar con los drones ('379' → '400'). El 07/12 el post de las 17:30 volvió a dar ERROR 'timeout' (2.º en una semana): revisa SIEMPRE el `status` del día anterior y reprograma el mismo `media`. Formatos nuevos a medir: '¿QUÉ ES MÁS PROBABLE?' (`odds_bars`, `dice`, `lock5`) y ADIVINA LA PELI CON EMOJIS (`rebus`, `marquee` en `dia_20261208.py`). Candidato a explotar: ENCUENTRA EL DIFERENTE (1.288 de alcance y 14,3 s el 07/12, 0 envíos). El top 5 de las 10:00 cayó a 471 tras 5 días seguidos: si vuelve a caer, cambia su franja o su gancho visual. Emoji con U+FE0F (❄️) se descolocan en fichas: usa emoji simples.

> **AVISO 07/12 (motor v48, VEREDICTO SEMANAL 1):** 30/11–06/12: 325 → 377 seguidores (+52, 7,4/día) frente a 385/día necesarios: los 10.000 NO son realistas (a este ritmo se llega a ~560 el 01/01). Propuesto a Carlos un hito realista (500 antes de Nochevieja; 1.000 solo con un reel de 50k+); hasta que conteste, la ciudad sigue contando hacia 10.000. SE QUEDAN: TOP 5 DE ANIMALES (1.100–1.450 de alcance todos los días, 4–5 envíos/1k), CIUDAD con petición en 2ª persona + drones (la que trae seguidores), '¿QUÉ HARÍAS / QUÉ PREFIERES?' (1.140–1.360, 13–17 s de tiempo medio) y NOTICIA ANIMAL de la semana (75,9 % view rate). SE MATAN: mitos de Navidad sin 'tú' (renos 165, flor de Pascua 215, uvas 167, kilos 263, vitamina C 147), storytime con monigote (250 y 305), POV histórico (230), misterio (171), calendario/fechas (151), experimento 1089 (592). Nuevos a medir hoy: PREGUNTA TRAMPA con voto (turrón y polvorón) y ENCUENTRA EL DIFERENTE (`find_grid`/`level_state` en `dia_20261207.py`: rejilla de emoji con un intruso, aro de cuenta atrás y círculo; el intruso puede ser el mismo emoji espejado, `flip_odd`). `getBestTimeToPostByNetwork` 07/12: igual que el 30/11 (lunes 10 h 5.528, 12 h 4.994, 18 h 4.206, 13 h 3.663) → horario sin cambios. Hugging Face sigue sin conexión (07/12): la voz sigue siendo supertonicR:5.

> **AVISO 06/12 (motor v47):** el 05/12 las franjas de tarde volvieron a 782–1.823 con ganchos directos: NO se propone bajar a 3 vídeos (lo que caía era el gancho). La CIUDAD con gancho-afirmación + calendario cayó a 253 y 0 envíos: la ciudad abre SIEMPRE con petición en 2ª persona ('¿Me ayudas…?') y lleva drones/foco; ADVENT sigue, pero como detalle, no como gancho. Drones: máx. ~4 caracteres por línea ('1 AMIGO' no cabe; '+1' sí). `V['vote']` admite 3 opciones ('1','2','3') → formato DOS VERDADES Y UNA MENTIRA (`dia_20261206.py`, `tcard`). Dibujos nuevos: `clam`, `reindeer` (astas que caen), `house`/`ticket` (pueblo que se dora), `cal`. EXPLOTAR esta semana = TOP 5 DE ANIMALES (único vídeo con envíos fijos) + MITO DE NAVIDAD con voto; candidatos si repiten: noticia animal de la semana (gorilas: 75,9 % view rate) y '¿qué harías tú?'.

> **AVISO 05/12 (motor v46):** VÍDEOS MÁS CORTOS: objetivo 20–28 s (`python3 dia_X.py dur` avisa si pasan de 28 s); el tiempo medio está en 11–14 s. CIUDAD: `ADVENT=dict(seg='s2', day=D, last=31, txt='+N', col=0xFF…, y=1120)` en el guion = calendario de adviento del reto (cada día se abre la casilla del día; prometido abrir una cada mañana hasta Nochevieja). Desde el 02/12 los posts de 13:00/17:30/19:30 caen a 150–530 vistas con view rate 50–57 %: si el 05/12 se repite con ganchos fuertes, proponer a Carlos el lunes bajar a 3 vídeos + ciudad. Dibujos 2D nuevos en `dia_20261205.py`: `gorilla`, `armadillo`, `opossum`, `santa`, `card`, `door`, `stick` (monigote presentador).

> **AVISO 04/12 (motor v45):** el 03/12 la CIUDAD con drones y la petición '1 amigo cada uno' fue el reel con más envíos (3 en 404 de alcance) y los seguidores subieron +10 (345 → 355): la ciudad diaria cierra SIEMPRE con esa petición concreta. Cartel de neón: `SIGN=dict(..., qy=3.1)` sube el encuadre para que el cartel no quede bajo los subtítulos. La fuente de `draw_text` no trae '♪' (salen cajas): usa `note()` de `dia_20261204.py`. Nuevo formato EXPLORAR probado: POV en segunda persona con siluetas a contraluz (tregua de 1914).

> **AVISO 03/12 (motor v44):** Tras programar, comprueba SIEMPRE el `status` de los posts del día anterior: el 02/12 el top 5 de las 10:00 dio ERROR 'timeout' en Metricool y no se publicó; si pasa, se reprograma el mismo `media` de static.metricool.com (no hace falta volver a subir el mp4). El 02/12 cayó toda la cuenta (151–251 vistas, ciudad incluida): no se mata ningún formato por ese día. Nuevo formato EXPLORAR probado: EXPERIMENTO CON EL ESPECTADOR (truco del 1089, `dia_20261203.py`: respuesta escondida en pantalla desde el frame 0). `draw_text` no pinta banderas emoji: usa `K.emoji`.

> **AVISO 02/12 (motor v43):** SERIE '¿Y si…?' PAUSADA (P26–P28 con 0 envíos): no se numera más hasta que un formato de serie vuelva a estar entre los 2 con más envíos/1.000. EXPLOTAR esta semana = RANKING TOP 5 con emoji (top 5 animales 3,68/1k) y MITO DE CRIANZA/NAVIDAD con voto (azúcar 2,52/1k). CIUDAD: `TREE.old=N` = bolas de días anteriores ya encendidas (repartidas); `bulbs` = total. Lleva 20 (02/12). `SNOWMAN` con `sign` = días que quedan (en el CTA, `at=[1.2,8.6], s=1.15`). Escena nueva `v3d/kilos.js` (báscula de baño, cola de voluntarios, calendario que pierde hojas). Emoji: las secuencias ZWJ (👨‍✈️, 🏴‍☠️) se dibujan partidas con `core.emoji`: usa emoji simples (🧔, ☠️). Los textos del post también se verifican: el 02/12 se quitó 'y no es el váter' del 4001 porque la fuente no lo dice.

> **AVISO 01/12 (motor v42):** DATO CLAVE: el día que volvió la CIUDAD (30/11) los seguidores pasaron de 325 a 340 (+15, el mejor día desde el 16/11) con 0 envíos en todos los vídeos: la ciudad diaria es lo único que hoy suma seguidores; no se toca. `ciudad.js`: `TREE=dict(seg='s3', at=[x,z], bulbs=N, shot=[dx,y,dz,qy])` en el guion = ÁRBOL DE NAVIDAD que crece piso a piso con 1 bola por seguidor nuevo y estrella final (sirve todo diciembre; buen sitio `at=[-3.2,10.5]`, delante de la noria; no lo pongas en [2.8,10]: tapa el panel). OJO: `NORIA.seg='s2'` pisa el plano del foco (`SPOT`) en s2: deja la noria en s3. 2D: `core.emoji(c,'🦈',x,y,tamaño,alpha,rot)` = emoji a color (Noto Color Emoji, OFL, ya instalado) para rankings y comparaciones sin dibujar a mano. Escenas nuevas: `v3d/azucar.js` (salón navideño con árbol de luces, MADRE nueva con melena `mom()`, niño que salta con envoltorios de colores, laboratorio con dos niños gemelos) y `v3d/segundo.js` (derivada de frena.js: viento en la calle en s3, globo con polos iluminados en s4, isla con BRÚJULA que gira loca en el CTA). Hugging Face sigue bloqueado el 01/12 (403 del proxy): el A/B de voz sigue con Supertonic sid 5 ritmo reel. Serie: la P1 (04/11) ya contó 'si la Tierra frena sales volando / océanos a los polos / día de 6 meses': no repetir esos datos (la P28 fue el tirón en g, el viento frente al récord de tornado y los polos).

> **AVISO 04/11 noche (decisión de Carlos, manda sobre todo lo anterior de voz):** la voz es ahora `supertonic:4` (la "voz 5" que eligió Carlos de Supertonic 3, femenina), porque no le gustaba `em_alex`, y pidió que respete más las pausas. Ya está en `core.VOICES`. Es local y se baja de GitHub en setup.sh. No la cambies sin un A/B que Carlos escuche. Si `voice.FALLBACK_USED` no está vacío, algún vídeo salió con Kokoro: dilo en el resumen. Guion: la voz se atropella y se entiende peor con frases muy cortas en cadena ('Míralos. Uno pisa.'), así que une ideas en frases de 5 palabras o más. Antes de renderizar cada vídeo ejecuta `sys.path.insert(0,'/home/claude/tts2'); import check_voice; print(check_voice.check(V['segs']))` y reescribe los segmentos que salgan: Whisper falla algo en frases cortas y con cifras, así que mira si el error es real. Las pausas alargan un 10-15 %: respeta 25-38 s.

> **AVISO 01/11 noche (cambio de Carlos en directo, manda sobre el prompt de la tarea programada):** la voz es ahora `kokoroN:em_alex` (muestra D, modelo Kokoro completo) y el reto diario es la CIUDAD (`real/ciudad.py`), no la montaña. Si el prompt de la tarea programada todavía dice "em_santa" o "montana.py", está desactualizado: no reviertas `core.VOICES` y usa `ciudad.py` (`montana.py` ya redirige a `ciudad.py`; desde 04/11 usa `ciudad3d.py`).

> **AVISO 02/11 (dato de Metricool):** los TRIAL REEL NO funcionan en esta cuenta: el 804 (mito perro y cola, 01/11 17:30) dio ERROR 'The instagram account does not meet the trial reel follower requirement' y NUNCA SE PUBLICÓ. Instagram no dice el mínimo en nada que hayamos podido leer. Hasta que la cuenta crezca, los 4 van como REEL normal aunque el prompt pida un Trial; reintenta un solo Trial cuando pase de 1.000 seguidores. Tras programar, revisa también el `status` de los posts del día anterior en `getScheduledPosts` (un post PENDING puede acabar en ERROR horas después).

**Cuenta:** @videosparadormir2018. **Desde el 27/10/2026 se publica SOLO en Instagram** (TikTok no daba alcance). Vídeos faceless de curiosidades, en español.

**Objetivo (Carlos, 31/10):** de ~100 a **1.000 seguidores**, y subir likes, envíos y comentarios. Diagnóstico 31/10 (155 reels): techo de ~1.300 vistas por reel, 0–1 envíos, likes 1,5–2,5%, tiempo medio 11–18 s; publicar 10 o 67 al día da las mismas ~1.050 vistas por reel → el volumen no ayuda, la calidad y la compartibilidad sí. Cada ejecución (05:47) hace lo siguiente:
1. Revisa lo publicado y cómo ha funcionado.
2. Investiga.
3. Mejora el motor.
4. Genera **4 vídeos de calidad + 1 montaña** y los programa en Metricool.
5. Limpia el repo.

El trabajo pesado tiene que estar terminado hacia las 07:00.

> **AVISO 04/11 (decisión de Carlos, manda sobre lo anterior):** 1) La CIUDAD ahora es 3D: `python3 real/ciudad3d.py <antes> <ahora> <slug>`, guion propio en `real/ciudad_guion_<slug>.py` (FRESH = ventanas de color nuevas), estado en `real/ciudad_state.json` (añade ahí las nuevas tras publicar). Hitos: 200, 250, 500… Cada edición trae algo nuevo y visible. 2) 2 de los 4 vídeos diarios van en 3D con `real/v3d/` (escena propia: añade `script` al job; ver `ciudad3d.py`), medidos frente a los no 3D durante 7 días. Render: ~1 s/frame con 2 CPU; Chromium puede caerse en renders largos y `render.mjs` retoma los frames ya hechos. 3) Voz v7: em_alex a 1,08 (preguntas 1,12) y mezcla sin aecho (`V['dry']`, por defecto True). Carlos eligió seguir con voz local (no externa) el 04/11; Hugging Face sigue bloqueado.

> **AVISO 04/11 mañana (motor v15):** para un vídeo 3D nuevo: escena en `real/v3d/<x>.js` que importa `./bloques.js` y un guion que llama a `v3d_run.run3d(V,'<x>.js',overlay=fn)`. Revisa stills con `run3d(...,stills=[t1,t2])` y `sheet.py` antes del render: la franja superior (hasta ~y=700) es de subtítulos y en el CTA el botón de seguir ocupa y=1120–1540; deja el sujeto fuera de ahí. Reutiliza capataz y abuela.

> **AVISO 05/11 (motor v16):** el reto de 1.000 en 24 h terminó sin llegar; 1.000 queda como meta sin plazo hasta que Carlos elija otro reto. Render 3D: `render.mjs` añade desenfoque de movimiento en los cortes; ~1,9–2,9 s/frame con dos a la vez. Para esperar un render usa `ps aux | grep "[n]ombre"`: `pgrep -f nombre` se encuentra a sí mismo y cuelga el bucle. Si lanzas varias esperas, en serie, no en paralelo.

> **AVISO 06/11 (motor v17):** multitudes y partículas en `v3d/bloques.js` (`crowd`, `puffs`, `snow`). Whisper en `check_voice` con los renders 3D en marcha tarda >8 min: lánzalo con nohup a un log, no en primer plano. Para matar un render no uses `ps | grep` con texto que también salga en tu propio comando (mata el shell). La CIUDAD tiene ya la noria hasta la 300 (`NORIA` en el guion). Franja: 10:00 rindió lo peor dos días seguidos; se está probando con otro formato (06/11).

> **AVISO 07/11 (motor v18):** en `v3d/bloques.js` hay `label3d` (cifras y rótulos dentro de la escena), `ruler` (regla a escala), `plane`, `stars` y `voxGlobe`. En retratos 1080×1920 con fov 35 el ancho visible es ~0,35× la distancia: para que quepan dos personajes separados 5 u, la cámara va a ~25 u (los planos de 12–15 u del primer intento cortaban a los personajes). Comprueba `check_voice` también en el guion de la ciudad (hoy 'nueve más' salía 'nuevas').

> **AVISO 08/11 (motor v19):** el MITO vuelve al motor 2D (4 mitos 3D seguidos por debajo: media 788 vistas); el 2º 3D del día puede ser el RETO si la pregunta se enseña quieta y exacta y el 3D solo muestra la respuesta (`foldNet` en `v3d/bloques.js`, ejemplo `reto_plegado.py`). Anillos reutilizables: `ringSystem`, `skyArch`. Ciudad: guirnaldas de la noria desde la pieza 25. Mientras rendericen dos 3D a la vez y corra Whisper, el render baja a ~3–4 s/frame: lanza los 2D y la ciudad en cola (`/tmp/queue.sh`-style: espera al PID del primero) para no ahogar la CPU.

> **AVISO 09/11 (motor v20):** CIUDAD con foco buscador (`SPOT=True` en el guion): úsalo los días de pocas ventanas, el vídeo prometió 'mañana el foco busca tu ventana'. Si un día crece poco (+1), dilo tal cual en el gancho; no se celebra como hito. Franja en prueba: SERIE 17:30 y MITO 19:30 (el mito a las 17:30 cayó 4 días seguidos, también en 2D). Escenas nuevas: `roche.js` (`tideMoon`), `agua.js` (`glass`). En planos espaciales verticales, gira la cámara 90° (`cam.rotateZ`) y bájala con `translateY` para que nada quede bajo los subtítulos. `cam.far` por defecto es corto: súbelo si usas `skyArch` o grupos lejanos.

> **AVISO 10/11 (motor v21):** CIUDAD: `SPOT=dict(sweep=True)` hace que el foco recorra una a una todas las ventanas nuevas del día; `NORIA=dict(seg='s3', fill=.42)` llena la noria en s3 y, el día que cruza la pieza 50, la noria ARRANCA en ese momento (ya está completa desde el 10/11: desde ahora gira siempre). La FRANJA DE 17:30 lleva 5 días por debajo de 1.000 con cualquier formato (mito 2D, mito 3D y la serie, que a las 19:30 hace ~1.350): la serie se queda a las 19:30; si el 10/11 el mito vuelve a caer a las 17:30, proponer a Carlos mover esa franja (p. ej. 15:00). `setup.sh`: si `apt-get update` se cuelga (10/11 colgó >10 min), mata el proceso apt por PID y el setup sigue sin espeak-ng (no hace falta). Escenas nuevas: `giro.js` (playa del ecuador, báscula, ciclo día/noche), `rayo.js` (tormenta, relámpagos, guardabosques).

> **AVISO 11/11 (motor v22):** `V['hush']='<id>'` deja en silencio total la pausa de ese segmento (pruebas que dependen de escuchar). VEREDICTO 3D tras 7 días (en learnings): el 3D sube likes/1.000 (+31 %) y view rate, pero tiene −17 % de vistas, el mismo tiempo medio y 0 envíos; propuesto a Carlos dejar el 3D solo para la SERIE y la CIUDAD. Hasta que conteste, 2 en 3D al día como pide el prompt. Las vistas caen todos los días desde el 04/11 en todos los formatos (463 de media el 10/11): prioriza ganchos que no pidan material y respuestas SÍ/NO. Franja: el 11/11 el RETO va a las 17:30 y el MITO a las 13:00 para separar franja y formato. Escenas nuevas: `ovejas.js` (oveja = personaje nº 3, cama, dormitorio, reloj, laboratorio con burbujas) e `inclina.js` (globo con eje que se endereza, reloj de sol con sombra real, polo).

> **AVISO 12/11 (motor v23):** ilusiones AUDITIVAS por código en `real/ilusion_audio.py` (Shepard–Risset; `layers(t)` para dibujar lo mismo que suena; `core.run(..., extra_audio=IA.mixer_hook(gain))` y `music=0`). Escenas nuevas: `v3d/arana.js` (`spider()`, `bed()`, `lieDown()` en `bloques.js`) y `v3d/cerca.js` (Sol de cubos, eje vertical Sol arriba/Tierra abajo, medidor de luz). Datos 11/11: las 17:30 no hunden un RETO (1.221); el MITO cae en cualquier franja y motor (6 de 6 <1.000): si el 2003 (arañas, 17:30) cae también, proponer a Carlos cambiar el hueco del mito por una 2ª prueba en directo SÍ/NO. Mientras renderizan dos 3D a la vez el render va a ~3,5 s/frame (unos 65 min por vídeo): lanza los 3D lo antes posible y programa los 2D en cuanto estén.

> **AVISO 13/11 (motor v24):** `V['dare']=(seg, 'TEXTO'[, y])` saca la pill de enviar durante 3 s al empezar ese segmento, con la pregunta todavía abierta (7 días con 0 envíos con la llamada solo en el CTA). Úsalo en retos y pruebas que NO sean de fijar la vista (en las `steady` rompe la ilusión). Texto ≤22 caracteres. Escenas nuevas: `v3d/sonambulo.js` (casa de noche con escalera, pose de sonámbulo, despertar confuso; `fov` por plano en interiores) y `v3d/lejos.js` (hielo que avanza desde los polos, límite y franja de zona habitable). Datos 12/11: el MITO volvió a pasar de 1.000 (arañas 1.160): no se propone todavía cambiar su hueco. Pasa `check_voice` ANTES del render aunque Whisper vaya lento (hoy el 3D se lanzó antes y el check se hizo con el render en marcha).

> **AVISO 14/11 (motor v25):** `real/palillos.py`: `candidates()` da 150 retos de palillos con solución ÚNICA entre dos números (añade el usado a `USED`). La pill `dare` en el reto coincidió con 10 comentarios (13/11): mantenla en retos y pruebas no fijas. Escenas nuevas: `v3d/dossoles.js` (`mkSun`: dos soles con dos sombras reales, doble atardecer, sistema binario, órbitas 1 y √2) y `v3d/leer.js` (dormitorio con linterna volumétrica, lectora incorporada, ojo de vóxeles con párpado y medidor de vista). En `skia` `image.toarray()` devuelve BGRA: invierte canales antes de tratar color por píxel.

> **AVISO 15/11 (motor v26):** CIUDAD: `SIGN=dict(lines=[..], seg='s3', col='#hex')` en el guion pone un cartel de neón sobre la ventana nueva (con `FRESH` del mismo color, y se añade a `ciudad_state.json` tras publicar). Escenas nuevas: `v3d/crece.js` (báscula, salto con regla, globos ×2, cohete) y `v3d/pelo.js` (calle de invierno, `virus()`, laboratorio con barras 3D, nariz por dentro). Las pruebas de COLOR con píxel medido dan el mejor tiempo medio de la cuenta (fresas 25,7 s): la de hoy es la rejilla de asimilación (no repetir). Propuesto a Carlos sustituir el hueco del MITO (8 de 9 <1.000); hasta que conteste, la mezcla del prompt.

> **AVISO 16/11 (motor v27):** CIUDAD: `DRONES=dict(seg='s3', lines=['+10','324'], at=[0,20,4], w=16)` en el guion → drones que dibujan dos cifras (o palabras cortas) sobre la ciudad. `v3d/bloques.js`: `mosquito()` y `swarmPos()` (enjambres). Escenas nuevas: `v3d/mosquito.js` (terraza de noche, olfatómetro, barras horizontales, piel con penacho de olor) y `v3d/encoge.js` (Tierra ÷2, `airLoss`, Marte). Whisper confunde frases CORTAS con cifras ('Tres menos seis, igual a nueve'): en retos numéricos mete las cifras dentro de una frase larga ('Esta cuenta dice que tres menos seis es igual a nueve'). Letras sueltas ('el cuadro A y el B') también se entienden mal: nómbralas por su sitio.

> **AVISO 17/11 (motor v28):** CIUDAD: `SNOW=dict(seg='s3', ground=True)` en el guion → nevada (copos + suelo blanco); prometido 'la próxima, tu ventana se enciende bajo la nieve': mantener SNOW en la próxima ciudad que crezca. `v3d/bloques.js`: `voxShell()` (planeta de cubos cortado en cuña con capas). Escenas nuevas: `v3d/hueca.js` (Tierra hueca, interior con capataz flotando) y `v3d/bizco.js` (salón; `crossEyes` pone bizco al personaje; par de ojos con recto medio). OJO: en 3D NO uses un dedo levantado delante de la cara (se lee como peineta): usa un lápiz u otro objeto. NUNCA borres `outdaily/*.wav` mientras haya un montaje en marcha (17/11 se perdieron dos montajes; `core.run` ya no se cae, pero el mp4 se rehace). Los 3D salen a menudo de 38–40 s: mide la duración con `prev` ANTES del render y recorta el guion ahí, no después. La ciudad del 16/11 (drones, gancho-afirmación) se hundió a 369: gancho de la ciudad en PREGUNTA con 'tú'.

> **AVISO 18/11 (motor v29):** NO lances más de 2 Chromium a la vez ni Whisper con dos renders 3D: el 18/11 la VM se reinició con render de la ciudad + montaje 2D + stills + Whisper (se pierde lo que estaba en marcha; los frames ya hechos se conservan y `render.mjs` retoma). CIUDAD: `SNOWMAN=dict(seg='s3', at=[x,z], sign='N', shot=[dx,y,dz,qy])` (muñeco de nieve con cartel); `SPOT.shot=[dx,dy,dz]` encuadra a mano la última ventana nueva y `SPOT.nodim=True` no apaga la ciudad en s2 (el plano automático se iba lejísimos cuando las nuevas caen en dos edificios). `real/hibrida.py`: imágenes híbridas (cerca/lejos) con assert. `v3d/bloques.js`: `toad()`. Escenas nuevas: `v3d/caida.js` (caída libre radial al Sol con días) y `v3d/sapo.js` (jardín). RETO DEL ESPEJO: en un espejo real los números también salen reflejados (se leería bien la hora): la esfera reflejada va SIN números. Si el 18/11 vuelve a salir todo <500 vistas (17/11 se hundieron los 5, serie incluida), avisa a Carlos de posible limitación de alcance.

> **AVISO 19/11 (motor v30):** `V['grade']=[(seg, s, saturación[, sepia]), ...]` en un guion 3D gradúa toda la imagen (0 = blanco y negro, 1 = color; sepia 0–1) con interpolación suave: gancho en B/N que se tiñe, flashback en sepia. Escenas nuevas: `v3d/suenos.js` (`dreamIsle(gris)`, dormitorio doble, tele antigua con nieve, barras 3D) y `v3d/negro.js` (`blackHole()`, Sol de cubos que colapsa, escarcha sobre el globo). 2D: ilusión de Ouchi por código (`dia_20261119.py`). ALCANCE: 16–18/11 la cuenta cayó ~80 % en todos los formatos (media 287 vistas el 18/11, serie incluida) y los seguidores bajaron 332 → 330; se avisó a Carlos para que mire 'Estado de la cuenta' en la app. Si el 19/11 sigue igual, NO lo atribuyas a un formato: compáralo con el día y sigue la mezcla. Los rótulos 3D (`label3d` con sprite) se dibujan ENCIMA de todo: no los pongas en la franja de subtítulos (y<700) ni a la altura del texto del rótulo de fuente (`K.tag` a y=1840); revisa un frame de cada segmento con rótulo antes de subir. `send` ≤ 30 caracteres (el de 2703 se salía de la pill).

> **AVISO 20/11 (motor v31):** `v3d/bloques.js`: `hand()` (mano de bloques articulada: `curl`, `xray`, `knuckles`). Escenas nuevas: `v3d/nudillos.js` (manos que crujen con chispas, rayos X, corte de articulación con burbuja) y `v3d/cubo.js` (`cubePlanet`: esfera ↔ cubo, mares y cúpulas de aire por cara, personaje que se inclina con la gravedad calculada). 2D: disco de Benham por código (`dia_20261120.py`, assert de gris). Encuadre 3D: dos manos de bloques lado a lado necesitan la cámara a ~36–38 u; un planeta de 20 u de lado, a ~100 u. Rótulos con cifras que cambian: mejor pill 2D en el overlay que `label3d` (se cortaba por el borde). Franja en prueba: el MITO 3D va a las 13:00 (los 3D de 17:30/19:30 llevan 3 días <210 mientras los 2D de mañana vuelven a 800–1.200).

> **AVISO 21/11 (motor v32):** `v3d/bloques.js`: `hoop()`, `glassCup()`, `candle()`, `wallClock()`. Escenas nuevas: `v3d/lunag.js` (gravedad distinta: báscula, salto real con canasta, vasos que caen, aire que se escapa; reutilizable para la Parte 19 'gravedad de Júpiter') y `v3d/dossuenos.js` (dormitorio de noche con vela y vecina). En `lieDown`, el personaje TUMBADO es `sitUp(Math.PI/2)`; `sitUp(0)` lo pone de pie dentro de la cama. Barras, cronómetros y cifras que cambian: mejor en el overlay 2D que en 3D (se salían del plano). Pasa `check_voice` del 2D ANTES del render (hoy se rehízo el 2902 por eso). El 20/11 volvió el alcance en todo (incluidos 3D de tarde): la caída 16–19/11 fue de la cuenta.

> **AVISO 22/11 (motor v33):** `v3d/bloques.js`: `gasGiant()` (planeta gaseoso con bandas que se mueven y Gran Mancha Roja), `mug()` y `steam()`. Escenas nuevas: `v3d/jupiterg.js` (gravedad de Júpiter; reutilizable para otros planetas cambiando G1) y `v3d/cafe.js` (cocina, depósito 'agua de tu cuerpo' con `tank()`, laboratorio con 50 voluntarios). Dentro de un grupo desplazado (GL en x=600) los hijos van en coordenadas LOCALES. Los rótulos 3D grandes (carteles de pared) caen en la franja de subtítulos en planos abiertos: ocúltalos fuera de su segmento. Seguidores planos 5 días (331): propuesto a Carlos publicar la ciudad con un reto corto con plazo aunque no crezca; hasta que conteste, la regla de no publicarla.

> **AVISO 23/11 (motor v34):** `core.eyedropper(c,x,y,a)` mide el píxel REAL del frame (llamar dentro de la escena, después de dibujar la imagen): úsalo en todas las pruebas de color/gris en vez de escribir la cifra a mano, con `V['clean']=True`. `v3d/bloques.js`: `cheese()`, `kitten()`, `croc()` y `dreamIsle()` (ya no hace falta copiarla de suenos.js). Escenas nuevas: `v3d/queso.js` y `v3d/urano.js` (plaza de Madrid con el Sol en el cielo: fov 58 y cámara mirando hacia arriba). Los mp4 con grano y degradados grandes salen de 50–90 MB: recomprímelos con `ffmpeg -c:v libx264 -crf 21 -preset medium -c:a copy` antes de subir (GitHub avisa por encima de 50 MB y rechaza por encima de 100). Ojo: `cd X && nohup … &` deja el `cd` dentro del proceso de fondo.

> **AVISO 24/11 (motor v35):** `V['vote']=(seg_revelación, ('SÍ','NO'), índice_correcto[, y])` pone dos botones de voto desde el frame 0 y, en la revelación, tacha el incorrecto y sella en verde el correcto: úsalo en MITOS y pruebas SÍ/NO (y ≥1580 para no pisar la ilusión ni el CTA). Escenas nuevas: `v3d/calcetines.js` (dos camas, `feet()` con/sin calcetines, calor por los pies) y `v3d/reves.js` (`spinAngle` globo que frena y gira al revés, superordenador, amanecer por el oeste + nevada, `makeLand()` desierto ↔ verde). Los rótulos 3D de paisajes vistos desde arriba caen en la franja de subtítulos: usa pill 2D (y≈1560). En `skia` `RRect` no tiene `makeOutset`: amplía el `Rect`. Mitos: 4 de los últimos 5 <1.000; si el 3203 (calcetines, con voto) cae también, recomendar a Carlos cambiar el hueco del mito.

> **AVISO 25/11 (motor v36):** `real/sheet.py` pinta sobre los stills las zonas prohibidas (SUBT y<700, CTA 1120–1540, PILL ~1580, TAG ~1840): úsalo SIEMPRE para revisar los 3D antes del render. `core.run` recomprime solo los mp4 de más de 45 MB (ya no hace falta el ffmpeg a mano; si un 3D se monta con un proceso que importó `core` antes del cambio, llama a `core._shrink(mp4)`). `v3d/bloques.js`: `voxMoon()` con `bump()`. Escenas nuevas: `v3d/gato.js` (gato de bloques, edificio de 20 pisos, balcón con red, sala de veterinario con rebaño instanciado) y `v3d/doslunas.js` (plaza con dos lunas, miniluna, choque lento de lunas). El MITO con voto (`vote`) pasó de 1.000 (calcetines 1.429): mantener `vote` en todos los mitos. Dato del gato 'por encima de 7 pisos se hacen menos daño': NO verificado en fuente primaria, no usarlo sin leer el artículo.

> **AVISO 26/11 (motor v37):** `v3d/bloques.js`: `turkey()`, `sofa()`, `balance()`, `zzz()`, `feast()`. Escenas nuevas: `v3d/pavo.js` (comedor de fiesta, báscula de platos, torre de raciones) y `v3d/sinluna.js` (puerto con marea y regla, globo con eje que se bambolea). 2D: `real/apertura.py` (poste de barbería con ventana animable y assert de dirección). En portrait, un `crowd()` detrás de una mesa de 3 u de alto necesita escala ≥1,7 para que asomen las cabezas. Los 3D de 17:30/19:30 llevan dos días a la cola (259 a 12 h, P21 713 a 36 h): hoy el mito 3D va a las 13:00 y el reto 2D a las 17:30 para separar franja y formato; leer el resultado mañana antes de mover más.

> **AVISO 27/11 (motor v38):** `v3d/bloques.js`: `dog()` (perro con `guilt`, `wag`, `sit`). Escenas nuevas: `v3d/perro.js` y `v3d/luna2x.js` (láser Tierra–Luna, Luna escalable). DATO CLAVE 26/11: el mito 3D a las 13:00 hizo 523 y el reto 2D a las 17:30 1.591 → lo que hunde es el 3D, no la franja (tres días seguidos por debajo de 530 los 3D). Recomendado a Carlos dejar el 3D solo en la serie o quitarlo; mientras no conteste, los 3D van a 17:30/19:30 y los 2D a 10:00/13:00. Ojo: un comando que hace `timeout` en primer plano mata también los `nohup … &` lanzados en él: lanza los renders con `setsid nohup … < /dev/null &`.

> **AVISO 28/11 (motor v39):** `V['sfx']` = efectos sintetizados programados ('bell', 'tick', 'bubble', 'click'; offset 'eX' = X s tras la voz del segmento) y `core.sfx_times` para sincronizar el dibujo: en retos donde se cuenta o se oye algo, que SUENE. `v3d/bloques.js`: `goldfish()`, `fishbowl()`. Escenas nuevas: `v3d/pez.js`, `v3d/dia48.js`. Black Friday (27/11, gancho de texto con cifras y porcentajes) se hundió a 138 con 47 % de view rate: en retos, gancho CORTO (≤7 palabras) + imagen, nunca un enunciado largo que haya que leer. Pasa `check_voice` del 2D antes de lanzar el render (hoy se rehízo el 3602).

> **AVISO 29/11 (motor v40):** `core.hook_lint(V)` avisa (y escribe en /tmp/hook_lint.log) si el gancho tiene >7 palabras en el rótulo, >2 cifras o '%', o la pregunta hablada llega tras >16 palabras: si sale el aviso, reescribe el gancho antes del render. `v3d/bloques.js`: `ears(o)` + `o.setEars(k)` (orejas en cualquier personaje; de frente casi no se ven: plano 3/4 y cabeza girada hacia la cámara), `nieto()` (personaje nº 8) y `dryGlobe()` (mares que se secan). Escenas nuevas: `v3d/orejas.js` y `v3d/oceanos.js` (DIORAMA EN CORTE: para enseñar cambios de nivel —mar que se vacía, agua que sube— un corte tipo acuario se lee mucho mejor que un paisaje abierto, que salía como 'tierra marrón'). Los botones de voto (`vote`, y≈1770 en 2D) tapan cualquier pill del gancho por debajo de y≈1700: pon las pills del frame 0 por encima de y=1450. 28/11: los dos 3D de tarde (1.330–1.341) empataron con los 2D y se llevaron los 3 envíos: vigilar si se repite antes de mantener la recomendación de bajar el 3D.

## 0. Preparar el entorno (sesión nueva)

```bash
git clone --depth 1 -b media-tmp https://github.com/Carlitosff/pc-health-check /home/claude/vpd
bash /home/claude/vpd/engine/setup.sh      # recrea /home/claude/tiktok, /home/claude/tts y las texturas
```

Si el repo no está en la sesión: `add_repo` con owner=Carlitosff, repo=pc-health-check, access=push.

## 1. Revisar lo publicado (antes de idear nada)

- Lee `engine/used_topics.md` y los scripts de días anteriores en `engine/tiktok/real/dia_*.py`. **Prohibido repetir** un tema o un dato, incluso reformulado.
- Saca métricas de Metricool de los últimos 7–14 días:
  - Herramientas: `getAnalyticsAvailableMetrics` y luego `getAnalyticsDataByMetrics`.
  - Datos: Instagram reels (TikTok ya no se usa), con vistas, retención/tiempo medio, likes, comentarios, compartidos, guardados y seguidores ganados.
- Anota en `engine/learnings.md` qué formatos, hooks, duraciones y horas rinden más y cuáles menos (con números). Lo que funcione se repite con temas nuevos; lo que falle se cambia o se abandona.
- Si Metricool trae datos de competencia (connector competitors), úsalos.

## 2. Investigar (WebSearch, modo extended si hace falta)

- Busca qué está funcionando ahora en cuentas grandes de curiosidades, datos y "sabías que" en español e inglés, en TikTok y Reels:
  - Tipos de hook.
  - Duración.
  - Ritmo de cortes.
  - Formatos virales (tests, "no parpadees", "parte 2 en mi perfil", historias reales, comparativas de escala, experimentos famosos, rarezas históricas…).
- Busca **datos nuevos y potentes**, mejor si son concretos y con nombre y fecha. Ejemplos de tono: "En 1971 un profesor de Stanford…", "En 2018 un estudiante descubrió…", "Este pueblo…".
- **Cada dato se verifica en al menos una fuente fiable antes de usarlo.** Si es mito o no se puede confirmar, fuera. Antecedentes:
  - "100.000 km de vasos sanguíneos" es un mito.
  - Lo de que la Torre Eiffel crece 15 cm se descartó por no poder verificarse.

## 3. Mejorar el motor (cada día, al menos 1 mejora concreta)

- Mejora el código de `engine/tiktok` en alguno de estos frentes:
  - Visuales: más realismo, texturas, partículas, cámara, transiciones.
  - Animación y movimiento.
  - Voz: prosodia, pausas, énfasis, velocidad.
  - Subtítulos.
  - Mezcla de audio y SFX.
  - Hooks de los primeros 1,5 s.
- Las mejoras se guardan en el repo (`engine/tiktok/...`) y se registran en `learnings.md` → "Cambios del motor".
- Se pueden usar recursos gratuitos alcanzables desde la sesión (GitHub, npm, PyPI) si mejoran el resultado y la licencia lo permite. Nunca subas al repo público material con licencia restrictiva: se descarga en `setup.sh`.

## 4. Elegir los 4 vídeos del día (HISTÓRICO hasta el 29/11: desde el 30/11 manda la mezcla 2 explotar + 2 explorar de arriba)

Solo 4, así que cada uno tiene que poder ser el mejor de la semana. Criterio nº 1: **¿alguien se lo mandaría a un amigo?** (los envíos por DM son lo que hace que Instagram amplíe un reel; con 0–1 envíos nunca pasa del primer grupo de ~1.200).

Mezcla fija:

| Cantidad | Formato | Por qué |
|---|---|---|
| 1 | **Prueba con tu cuerpo / ilusión que se hace en directo** ("pon los dedos así", "mira el punto") con pregunta visual en el gancho | Únicos con 6–8 envíos (dedo flotante, dedos nunca se tocan) |
| 1 | **Reto para retar a un amigo** (conteo, "¿a que no lo ves?", 3 segundos) con respuesta CALCULADA y CTA "envíaselo a quien crea que lo saca" | Más comentarios (triángulos 1.727, 7 comentarios) |
| 1 | **Mito con "tú"** ("te enseñaron mal…", "tu perro…", "tu cuerpo…") con dato fuerte y fuente con nombre y fecha | Mejor view rate (70–77%) |
| 1 | **Serie** (ilusiones por temporadas, o historia en partes / espacio "lo prometido") que obligue a seguir para ver la siguiente | Da motivo para SEGUIR |

**Listón de calidad (obligatorio, no se publica si falla):**
- Gancho que se entiende sin sonido en el frame 0 (pregunta visual, no texto genérico). Nada de "3 datos de…" sin imagen que obligue a mirar.
- Guion corto: 25–38 s con la voz v5 (las pausas alargan); máx. 6 segmentos; un re-gancho a mitad; la revelación lo más tarde posible.
- Movimiento en todos los planos (cámara, partículas, transiciones); nada estático más de 1 s salvo que la ilusión lo exija.
- Revisa la preview de CADA vídeo (`prev`) y un frame del mp4 final; si algo se ve pobre o solapado, rehazlo antes de subir. Mejor 3 buenos que 4 flojos: si uno no llega, se publican 3 y se dice en el resumen.
- CTA final con acción concreta: comenta X / envíaselo a Y / sígueme para la parte 2.

Fuera: IA/noticias, debates, datos pasivos de espacio sin escala visual, números grandes sin imagen, "haz esto con tu cuerpo" sin pregunta visual (brazo flotante 281, Aristóteles 142).

- **Series:**
  - A veces explícitas ("Parte 1/3").
  - A veces **implícitas**, sin decir "parte": un cliffhanger tipo "lo que pasó después lo cuento mañana…" o "…y eso no fue lo más raro. Sígueme".
  - Las partes siguientes salen otro día. Anota las series abiertas en `used_topics.md` y dales prioridad.
- **(SUSPENDIDO 02/11, ver aviso arriba) TRIAL REEL (Metricool `instagramData.type: "TRIAL_REEL"`):** 1 de los 4 al día (el más experimental: gancho nuevo o formato nuevo) se publica como Trial Reel, que solo se enseña a gente que no te sigue. Así se prueban ganchos sin gastar el alcance de los seguidores. Anota en learnings cuál fue y cómo rindió frente a los REEL normales.

## 4b. LA CIUDAD DE LA COMUNIDAD (desde 30/11: TODOS LOS DÍAS como marcador del reto 10.000; la regla de 'no publicar si no crece' de abajo queda DEROGADA)
`python3 real/ciudad.py <antes> <ahora> 8NN_ciudad_<ahora>`: 1 seguidor = 1 ventana encendida; los edificios se llenan de luz y la grúa levanta el siguiente. Estreno 01/11 23:45 con 113 (antes=0 = vídeo de estreno). Hitos: 250 = primer rascacielos, 500, 1.000, 2.000, 5.000, 10.000. Mismas reglas que la montaña (seguidores reales IGEV01, no publicar si no crece, 11:30, texto '…ventanas encendidas 🌃', firstComment 'Comenta ENCIENDE LA MÍA…').

## (Histórico) LA MONTAÑA DE LA COMUNIDAD (31/10–01/11)
Es el formato que más seguidores trae (611: +35 en una noche; 612 → 60; 613 → 90). Cada producción hace 1 vídeo extra (el nº 5):
1. Seguidores REALES: `getAnalyticsDataByMetrics` con IGEV01 (Instagram Evolution > Followers) de los últimos 3 días; usa el último valor. Si Metricool no trae el de hoy, usa el último disponible y no inventes. El 'antes' es el N del último vídeo de montaña (ver `used_topics.md` → MONTAÑA).
2. `python3 real/montana.py <antes> <ahora> 6NN_montana_<ahora>m` (preview con `prev` como 4º argumento). Hitos automáticos: 100 m nieve, 250, 500, 1.000, 2.000, 5.000, Everest 8.849.
3. Si no ha crecido (o ha bajado), NO publiques montaña ese día: no se celebra un estancamiento.
4. Prográmalo a las **11:30** (franja de máxima actividad según Metricool). Texto: 'La montaña ya mide N metros ⛰️ …' + firstCommentText 'Comenta YO SUBO…'.
5. Anota en `used_topics.md` → MONTAÑA el nuevo N y la fecha.

## 5. Reglas fijas del dueño

- **Voz v8 (desde 04/11 noche, ELEGIDA POR CARLOS: voz 5)**: `supertonic:4` = Supertonic 3 int8 a 44,1 kHz (`tts2/supertonic_tts.py`), speed 1,1 (preguntas 1,14), 20 pasos, misma cadena EQ + compresión. Pausas: silencio exacto entre frases (0,55 s) y dentro de la frase '...' en comas y dos puntos, para que pare el propio modelo, ajustando huecos a 0,30-0,38 s. NO sintetices por cláusulas ni cortes por posición estimada (probado: 'sin papaya', pausas a mitad de palabra). Frases cortas: regenera más despacio (RATE). Subtítulos con `voice.speech_warp`. Licencia del modelo: OpenRAIL-M, revisar antes de monetizar. Respaldo automático: Kokoro em_alex.
- **Voz v6 (desde 01/11 noche, ELEGIDA POR CARLOS: muestra D)**: `kokoroN:em_alex` = Kokoro v1.0 completo fp32 (`tts/kokoro-v1.0.onnx`, lo baja setup.sh) con síntesis por FRASE entera (entonación natural), comas alargadas a 0,22 s y cadena EQ + compresión (`voice._polish`). Motivo: em_santa sonaba plana/robótica y no le convencía el timbre. Es el valor por defecto de `core.VOICES`; no lo cambies sin un A/B que Carlos escuche. (v5 em_santa queda en `core.VOICES_SANTA`.)
- **Voz v5 (desde 31/10 noche, ELEGIDA POR CARLOS tras A/B de 4 muestras)**: Kokoro local `em_santa` con pausas reales (`kokoroP:em_santa` en `core.VOICES`, `tts/kokoro_tts.synth_paced`): cada cláusula se sintetiza con su puntuación y se insertan silencios (coma 0,24 s, punto 0,44 s, pregunta 0,48 s). Carlos pidió expresamente 'respeta los tiempos, las comas': no quites las pausas. Las pausas alargan ~25%: escribe guiones más cortos para seguir en 31–40 s. No vuelvas a Piper salvo fallo (queda en `core.VOICES_PIPER`).
- (Histórico) **Voz v4 (31/10, 'menos robótica')**: Piper `piperS:` = síntesis por FRASE completa (no por cláusula), narrador davefx a 1,04 (antes 1,12) y sala ligera (aecho). Ya está en `core.VOICES`; no lo devuelvas a `piper:`. Probadas también es_MX-claude-high y es_AR-daniela-high (sherpa-onnx): acento no peninsular, descartadas por ahora. Para una voz claramente más humana (XTTS/F5) hace falta huggingface.co, que está bloqueado en la sesión: si Carlos lo habilita, probar A/B.
- Español. **Voz v3 (desde 26/10): Piper local con voces de locutores reales** (`tts2/piper_tts.py`, definidas en `core.VOICES`: narrador `piper:es_ES-davefx-medium:0` a 1.12, preguntas `piper:es_ES-sharvard-medium:1` a 1.08). Síntesis por cláusulas con pausas naturales. Kokoro queda solo como respaldo. **Nunca Higgsfield ni servicios externos para la voz.** Si mejoras la voz (otro modelo alcanzable desde GitHub/npm/PyPI), compáralo con un A/B antes de cambiar.
- (DEROGADO 29/11: los monigotes vuelven como una opción más, no todos los días.) Visuales con movimiento constante.
- 20–35 s (desde 30/11), 1080×1920, 30 fps. Hook en el primer segundo. Subtítulos palabra a palabra con las keywords resaltadas.
- Marca de agua `@videosparadormir2018`. CTA final: seguir + comentar, con un teaser del siguiente.
- Desde 29/10 (motor v7): en los vídeos compartibles (tests, retos, animales/mascotas, espacio) añade `V['send']='ENVÍASELO A …'` (destinatario concreto: 'a alguien con perro', 'a un amigo y que lo pruebe'). Los envíos por DM son la señal de alcance más fuerte en IG.
- Desde 30/10 (motor v8): en todos los vídeos añade `V['rehook']=(seg_central, 'TEXTO')` (re-gancho a mitad: 'ESPERA… AHORA LO MÁS LOCO', 'AQUÍ FALLA CASI TODO EL MUNDO'). Duración objetivo 31–35 s (espacio/historias hasta 43 s): el tiempo medio se queda en 13–16 s.
- Desde 31/10 (motor v9): en los vídeos con respuesta o dato diferido (retos, ilusiones, mitos) añade `V['reveal']=(seg_revelación, 'LA RESPUESTA')`: cuenta atrás visible hasta ese segmento. Ojo: Metricool puede tardar >18 h en traer los reels del día anterior; si no están, usa el lote de hace 2 días.
- Franjas 12:30 y 15:00: el test del 30/10 las rehabilitó (Hermann 1.351 a las 15:00, Napoleón 1.413 a las 15:30): lo que fallaba era el contenido. Los mejores siguen yendo de noche.
- Desde 31/10 tarde (motor v10): cama musical procedural automática (`core.music_bed`). Elige `V['mood']` ('misterio', 'epico', 'luz') según el tema; `V['music']=0` la quita (p. ej. si un vídeo necesita silencio total). Necesita scipy (setup.sh).
- Desde 01/11 (motor v11): las ilusiones que se ven EN DIRECTO (fijar la vista) llevan `V['steady']=True` y `clean=True` (nada se mueve ni parpadea).
- Desde 02/11 (motor v12): `real/paisaje.py` da fondos fractales de verdad (`sunset`, `cliff_wall`, `miranda_texture`, `fbm`, `ridge`). Para animales, usa SILUETAS a contraluz (`dia_20261102.labrador`), no el perro de espaldas de 804.
- Cap del gancho: en UN SOLO bloque (sin `|`), porque el frame 0 solo enseña el primer bloque y sin sonido no se entendía.
- Antes del render final, revisa las previews (`python3 archivo.py <idx> prev`): sin texto solapado y sin nada cortado.

## 6. Render

- Crea `real/dia_YYYYMMDD.py`. Salida a `/home/claude/tiktok/outdaily/`.
- Ejecuta `python3 real/dia_YYYYMMDD.py all`.
- Comprueba duración y audio con ffprobe.

- Desde 03/11 (motor v13): pasa `python3 real/qa.py outdaily/*.mp4` antes de subir; si da FALLO, se rehace (`--steady` solo para ilusiones de fijar la vista).

## 7. Subir a una URL pública (rama media-tmp)

```bash
cd /home/claude/vpd
cp /home/claude/tiktok/outdaily/*.mp4 .
cp /home/claude/tiktok/real/dia_*.py engine/tiktok/real/
git add -A && git -c user.name=vpd -c user.email=vpd@users.noreply.github.com commit -qm "vpd YYYY-MM-DD media"
git push origin media-tmp                 # push normal, nunca --force ni borrar ramas
```

URL de cada vídeo: `https://raw.githubusercontent.com/Carlitosff/pc-health-check/media-tmp/<archivo>.mp4`

## 8. Programar en Metricool (todo el mismo día)

- **Marca y zona:** marca **Videosparadormir**, blogId **7644457** (NUNCA el 7439936). Zona horaria Europe/Madrid.
- **Horario (desde 01/11, según `getBestTimeToPostByNetwork` de Metricool: pico 10–12 h ≈6.500, 17–18 h ≈4.800, 22–23 h solo ≈900):**
  - **10:00** vídeo · **11:30** MONTAÑA · **13:00** vídeo · **17:30** vídeo · **19:30** vídeo.
  - El mejor vídeo del día va a las 10:00 o 13:00. Revisa la curva de Metricool una vez por semana por si cambia.
  - Una serie no se publica antes que su parte anterior.
- **SOLO INSTAGRAM (decisión del dueño, desde el 27/10/2026):** no publiques nada en TikTok. providers = [{"network":"instagram"}] y sin `tiktokData`.
- **`createScheduledPost`**, con providers solo instagram:
  - `instagramData`: {type: "REEL", showReelOnFeed: true, isAiGenerated: true} (el Trial Reel del día: type "TRIAL_REEL").
  - **Audio en tendencia: RECHAZADO 01/11 (403, cuenta sin acceso al catálogo). No usar.** (Antes:) `instagramData.audioConfiguration` con un audio popular y `audioVolume` bajo (10–15) y `videoVolume` 100. Solo funciona si la cuenta es de empresa conectada a una página de Facebook: si Metricool lo rechaza, anótalo en learnings y no lo vuelvas a intentar.
  - `videoCoverMilliseconds`: 900 (portada = gancho XL ya dibujado; motor v5).
  - `firstCommentText`: la pregunta del CTA con respuesta concreta (desde 28/10).
  - `text`: una línea gancho con emoji (+ "· Parte N" si es una serie explícita), salto de línea y 5 hashtags (#sabiasque #curiosidades + 3 del tema).
- **Comprobación:** en la respuesta, `media` tiene que apuntar a `static.metricool.com`. Eso confirma que Metricool ya copió el vídeo. Verifica también con `getScheduledPosts`.

## 9. Limpiar el repo (cuando todos estén confirmados en Metricool)

```bash
cd /home/claude/vpd && git rm -q *.mp4 && git -c user.name=vpd -c user.email=vpd@users.noreply.github.com commit -qm "vpd YYYY-MM-DD clean" && git push origin media-tmp
```

Solo se borran los mp4 de la raíz; `engine/` y `stock/` se quedan. Si algún post falló en Metricool, no borres su vídeo hasta reintentarlo.

## 10. Registrar e informar

- Actualiza `used_topics.md` (temas, series abiertas, log del día) y `learnings.md`. Haz commit y push.
- Manda a Carlos con SendUserMessage:
  - Las 5 líneas: hora + título (4 vídeos + montaña).
  - 1 línea con la mejora del motor de hoy.
  - 1 línea con el aprendizaje principal sacado de las métricas.
  - Cualquier fallo, dicho claro.
