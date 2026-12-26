# SERIE "PACO Y LA CIUDAD" — biblia y manual (desde 24/12/2026)
Carlos validó el capítulo 1 el 24/12. Desde el 26/12 (orden de Carlos del 25/12) son 3 VÍDEOS AL DÍA, mínimo 2, todos en este estilo 3D:
- 13:00 gag suelto (12-18 s, se entiende sin la serie).
- 17:30 truco o reto para otra persona, contado por los personajes en escena (15-25 s).
- 20:15 capítulo de la serie (20-30 s).
No se le envían los vídeos a Carlos: solo un resumen breve.

## Qué es
Mini serie de comedia y tensión en 3D. Paco (obrero: casco amarillo, bigote, bufanda roja, chaleco) construye la ciudad y cada día le cae un lío. Carlos rechazó los vídeos anteriores porque "no me los trago, me falta chicha": prohibidas las diapositivas, tarjetas, emojis sueltos y la voz leyendo sobre un fondo.

## Subtítulos completos (Carlos, 25/12) — OBLIGATORIOS en los 3 vídeos
- TODO lo que dice la voz va escrito, literal y sincronizado, en bloques de 2-4 palabras con la palabra que suena en amarillo. Ya no valen los rótulos que resumen (`capt`/`capAt`/`cap()`: no usarlos).
- Lo hace solo `cap02/subs.js`: lee `text` y `tl` de tl.json y se pinta con `subs(t, capY)` en part3.js. `capY` = altura por frase (1450-1640). `mk.sh` ya lo incluye.
- Comprobar en la hoja de pruebas que no tapan caras ni el botón de seguir y que se leen todas las frases.

## Personajes
- PACO: valiente, bruto e ingenioso; arregla todo con lo primero que pilla. No habla; se le lee en la cara.
- ABUELA CARMEN: serena pase lo que pase, siempre con la cazuela de croquetas. Es el contrapunto cómico.
- EL CONDUCTOR del autobús 24 "A CASA": en pánico permanente.

## Reglas de cada capítulo
1. Peligro o problema VISIBLE en el fotograma 0, con rótulo ya puesto. Sin saludo, resumen ni introducción.
2. Problema → intento → intento más absurdo → sorpresa → corte en el peor momento. Cada 2 s pasa algo nuevo (cap. 1: 14 planos en 28 s).
3. Se entiende sin haber visto el anterior (una frase de contexto como mucho) y sin sonido.
4. Resuelve pronto (primeros 8-10 s) lo que quedó pendiente y abre un lío nuevo. Nunca engañar: lo prometido se cumple.
5. 20-30 s. Frases de voz de 3 a 10 palabras. Humor de situación, nada de violencia, sangre ni crueldad.
6. No repetir la mecánica del puente: cambiar escenario, objeto y tipo de problema. Escenarios: noria, metro, puerto, grúa, azotea, plaza, estadio, túnel, globo.
7. Escena, personajes y chistes propios. Nada de marcas ni personajes ajenos.

## El seguidor cuenta
Cada seguidor nuevo es un tablón (o la pieza que toque) para Paco. Usar SOLO la cifra real de Metricool; si hay cero o no hay dato, no decir cifra ni agradecer nada. No inventar comentarios ni prometer cumplir lo que pidan.

## Cómo se hace (carpeta por capítulo: engine/serie/capNN)
- Trabajar en una copia fuera del repo: `cp -r engine/serie/cap01 /home/claude/capNN; cd /home/claude/capNN; ln -sfn /home/claude/tiktok/real/v3d/node_modules node_modules` (antes, `bash engine/setup.sh`).
- `voz.py`: frases y pausas → voz.wav y tl.json (tiempos). Whisper falla en frases muy cortas sueltas; vale lo que entienda en la mezcla final (`w.py`).
- `ep1.js`: escena Three.js, personajes (`person()`, `face()`), `cuts` = planos, posición por plano, cámaras `C`, subtítulos `capt`/`capAt` (los ids de voz deben coincidir).
- `node film.mjs st 0 1.5 3 > ev.txt`: fotogramas de prueba st_*.jpg (la 1.ª línea de ev.txt es EV, que usa son.py). `montage` y mirarlos.
- `son.py`: música, efectos y mezcla → mix.wav. Los eventos van atados a EV.
- Render, 2 procesos a la vez (~6,5 min): `node film.mjs v 0 420 p1.mp4 & node film.mjs v 420 <total*30> p2.mp4 & wait`; unir con concat `-c copy` y añadir audio con `-c:v copy -c:a aac`.
- El mp4 debe pesar menos de 45 MB.

## Errores ya vistos
- Luces demasiado fuertes queman las caras: PointLight interior ≤ 3.
- El sprite "?" y los halos tapan la cámara en primeros planos: ocultarlos.
- `ang` de face(): positivo = decidido/enfado; negativo = miedo. Las cejas de Paco no pueden subir (atraviesan el casco).
- Cuando Paco está tumbado, la cabeza va a rotation.x -1.5 para que se le vea la cara.
- Subtítulos en y=1450 (1565 si tapan a Paco); cronómetro en y=330; nada importante por debajo de y=1650.

## Continuidad
- CAP. 1 (24/12, 20:15): Nochebuena. El autobús 24 va sin frenos hacia un puente roto. Paco pone 2 tablones, el sofá y el árbol; falta 1 pieza y se tumba él de puente. Corte con el autobús a 0,1 s. PROMESA: "Mañana, el final".
- CAP. 2 (25/12, 20:15, 29,5 s, 21 planos): "La noria". Paco aguanta el peso, el autobús frena en una montaña de nieve, no se cae ni una croqueta y todos cenan en la plaza (promesa del cap. 1 cumplida en 9,6 s). Paco monta una noria de celebración, le sobra un tornillo y la noria se suelta con la abuela y el conductor dentro. Rompe la valla de Paco; él se mete dentro y la frena corriendo al revés como un hámster; la abuela le ofrece una croqueta, se distrae, la noria arranca, se acaba la calle, salta por la rampa y vuela sobre el mar con Paco colgado (y la croqueta en la mano). Corte: cae hacia el barco de un pescador que mira hacia arriba. PIEZA: un tornillo. PROMESA: "Mañana, el aterrizaje".
- CAP. 3 (26/12, 20:15, 28,3 s, 16 planos): "La isla". La noria cae de pie justo detrás del barco del pescador y encaja: queda un barco de vapor con noria de rueda (promesa cumplida en 3 s, todos bien a los 7,9 s; Paco cae en brazos del pescador). Al amanecer paran a desayunar en una isla; huele a croquetas, la isla abre un ojo y es una BALLENA. Paco le da una croqueta con la caña, le encanta (el conductor acaba encima del chorro), quiere toda la cazuela y la engancha con la lengua. La abuela no la suelta; Paco y el conductor tiran de ella; la palmera se parte. Corte: resbalan hacia la boca. PIEZA: un flotador. PROMESA: "Mañana, abuela contra ballena".
- CAP. 4 (27/12): OBLIGATORIO resolver el pulso abuela-ballena en los primeros 8-10 s (gana alguien de forma graciosa, sin daño a nadie ni a la ballena; los pasajeros y el pescador están a salvo en el barco-noria). Después, lío NUEVO en otro escenario (tierra firme: metro, azotea, grúa, estadio...). No repetir animal gigante, ni mar, ni cosa que rueda.

## Personajes y decorados añadidos
- EL PESCADOR (cap. 2): chubasquero amarillo, barba blanca, calma total hasta que le cae algo encima.
- Decorado del cap. 2 en `cap02/part2.js`: plaza con ayuntamiento, calle de casas de colores (z 0..236), noria con 6 cabinas, valla que se rompe, rampa, mar con olas, barco. Reutilizable.

- EL CUÑADO (gag 26/12): polo rosa, tupé, gafas de sol en la frente, jersey azul al cuello. Aparca de oído. Su coche: rosa con rayas, matrícula CUÑAO 1. Los coches de Paco: PACO 1.
- LA CHURRERA (truco 26/12): dos moños, gorro blanco, delantal rojo. A Paco le gusta y no se atreve a pedirle el teléfono (hilo que se puede retomar).
- LA BALLENA (cap. 3): isla con palmera y arena encima, ojos con párpados, boca, lengua, cola. `cap03/escena.js`, grupo W3; `isl(q,x,z)` coloca a un personaje encima.
- Decorados nuevos: calle con coches aparcados, fuente con pato y grúa (aparca); plaza de noche con churrería y mesa (telefono); mar de noche y de amanecer, barco-noria (cap03).

## Manual: novedades del 26/12 (los 3 en ~40 min)
- El capítulo 3 usa el motor de `sueltos/base` (base.js, subs.js, comp.js, sfx.py), no el del cap. 2: un solo escena.js. Más rápido. Para trabajar: copiar `engine/serie/` entera a /home/claude/s y trabajar en capNN (mk.sh y son.py leen ../sueltos/base).
- Renders de hoy: 503 fotogramas 3 min, 671 en 4 min, 848 en 5 min. De uno en uno (2 procesos cada uno); mientras, escribir la escena siguiente.
- Para arreglar un plano: `node film.mjs v ini fin px.mp4` y empalmar p1 con trim+concat.

## Manual: novedades del cap. 2
- El capítulo se monta por trozos: `head.js` (escena y personajes comunes; `mkPaco()`, `mkAbu()`, `mkDri()` crean copias), `part2.js` (decorado, línea de tiempo y cámaras del capítulo), `cap.js` (subtítulo) y `part3.js` (composición 2D). `bash mk.sh` los une en ep2.js. Para un capítulo nuevo: copiar la carpeta y reescribir sobre todo part2.js, voz.py y los eventos de son.py.
- `bash prev.sh 0 1.2 3.4 ...` genera sheet.jpg con esos instantes (1 s por fotograma). Es la forma rápida de ajustar cámaras: 3 rondas bastaron.
- Dos mundos en grupos (`B` puente, `C2` ciudad) y se enseña solo uno.
- Render de 885 fotogramas con 2 procesos: 7,5 min. Si se corrige un plano, renderizar solo ese tramo y empalmarlo con `trim` + `concat` en ffmpeg.
- Con crf 17 el vídeo salió en 56 MB: codificación final a `-b:v 10500k -maxrate 16M` (39,5 MB).
- son.py podía pasarse del máximo de int16: ahora normaliza a 0,95.

## Errores vistos en el cap. 2 (ya corregidos)
- Casas, coches y farolas tapaban cámaras laterales: el lado derecho de la calle (`HX`) se oculta en esos planos y los `props` a menos de 7,5 m también.
- Los listones y radios de la noria tapaban la cara de Paco y de la abuela: se ocultan solo los que quedan entre la cámara y el personaje.
- Saltos de continuidad: el autobús estaba pegado en un plano y lejos en el siguiente. Comprobar la distancia entre planos seguidos.
- Las velas con halo aditivo quemaban la mesa: halo ≤ 1,0 y opacidad ≤ ,5.
- El subtítulo tapa bocas con facilidad: `capY` permite una altura por frase (1450-1640).
- Whisper confunde "valla" con "bala" y "la frena" con "la frec": son fallos suyos con frases cortas; los subtítulos lo aclaran.

## Métricas por capítulo
Referencia, reels del 10 al 23/12: 68 reels, tiempo medio 11,6 s, skip 41,4 %, 3,3 envíos por 1.000 de alcance, mediana 1.270 vistas, ~0,8 seguidores por 1.000 vistas. No juzgar antes de 24 h.
- CAP. 1 (medido el 25/12 a las ~7:00, solo 11 h publicado, PROVISIONAL): 1.745 vistas, 1.440 de alcance, 38 me gusta, 0 comentarios, 0 envíos, 2 guardados, tiempo medio 14,6 s de 27,8 (53 %), skip 27,3 %, view rate 72,7 %. Pista (no regla): menos skip y más tiempo medio que la referencia, pero cero envíos.
- Seguidores: 448 (23/12) → 450 (24/12).

## Gags y trucos sueltos (engine/serie/sueltos) — desde el 25/12
### Ya usados (no repetir en 14 días)
- 25/12 GAG "Los táperes de la abuela" (17:45, 18,4 s): Paco quiere irse, la abuela le apila táperes en el casco (croquetas, canelones, "por si acaso" y la sopa sin tapa), no cabe por la puerta, sale abierto de piernas, la abuela le lanza el pan y se cae todo; se queda a cenar con el cuenco de sombrero. "Y al irse..." enlaza con el principio (bucle). CTA: pásaselo a tu madre.
- 25/12 TRUCO "La croqueta imposible" (22:15, 24,4 s): talones a la pared, piernas rectas, coger algo a 30 cm sin caerse. Fuente: Scientific American / Science Buddies, "Balancing challenges". Paco y el conductor se caen, Paco tira la pared (la ventana le pasa por encima) y era la del baño del pescador. CTA: mándaselo a tu cuñado.
- 26/12 GAG "Aparcar de oído" (13:00, 16,8 s): el cuñado guía a Paco ("cabes de sobra"), rompe un parachoques ("es plástico"), Paco empuja la fila de coches en dominó y el último, el del cuñado, vuela a la fuente. Bucle: "Dale, dale...". CTA: a quien aparca de oído.
- 26/12 TRUCO "El teléfono del pescador" (17:30, 22,4 s): 5 primeras cifras del móvil ×40, +1, ×250, + 4 últimas, −250 = el móvil entero (comprobado con 200.000 números). En pantalla 123456789, que no existe en España. La abuela liga con el pescador. CTA: a quien no se atreve a pedirlo. El texto dice que se hace con la persona delante.
- Trucos anteriores (calculadora y mentalismo, del 18 al 24/12): animal, regalo, cumpleaños, edad y hermanos, aniversario, tarjetas 1-31, número de pie. Ver used_topics.md.

### Cómo se hacen (más rápido que un capítulo: ~35 min los dos)
- `sueltos/base`: base.js (motor, `mkPaco/mkAbu/mkDri/mkPes`, `hinge(P)` = torso que se dobla por la cadera con `P.up`, `reset`, `croq`, `steamUp`, `shotOf`), subs.js, comp.js (`base2d`, `pill`, `firma`), voz.py (lee guion.json), sfx.py (efectos + `music()` + `finish()`), qa.sh (hoja a 2 fps, volumen y Whisper).
- Copiar `sueltos/` a /home/claude/s (carpetas base y nombre), en la del vídeo `ln -sfn /home/claude/tiktok/real/v3d/node_modules node_modules`. Orden: guion.json → `python3 ../base/voz.py` → escena.js (un solo archivo) → `bash prev.sh 0 1.2 ...` → `python3 son.py` → `bash render.sh <fotogramas> salida.mp4` → `bash ../base/qa.sh salida.mp4`. Render: 6-8 min cada uno.
- Decorados reutilizables: comedor de la abuela con nevera, árbol, mesa y puerta (tapers); casa naranja de día con pared que cae, baño con bañera y cortina, calle con edificios (croqueta).
- A `hinge` no se le puede hacer `P.head.position.set(0,3,0)`: la cabeza cuelga de `P.up`.

### Errores nuevos
- raw.githubusercontent guarda el 404 varios minutos si se mira la URL antes de que el push entre. Usar la URL con el SHA del commit (`/pc-health-check/<sha>/archivo.mp4`): responde al momento.
- Un interior sin techo deja ver el cielo: poner techo y vigas (sin sombra).
- Un golpe contra el dintel no se ve desde fuera: ayudarse de estrellas, sacudida y sonido.
- Dos sesiones pueden subir a la vez a media-tmp: `git pull --rebase` antes de cada push.

- 26/12: una cola de render que espera con `pgrep -f "film.mjs v"` se encuentra a sí misma y no arranca nunca. Esperar con `pgrep -x ffmpeg` o lanzar a mano.
- 26/12: chispas `glow` aditivas a .9 queman caras: opacidad ≤ .4 y escala ≤ .6.
- 26/12: en los planos verticales de grupo, dos personajes con separación ±2 a 10 de distancia se salen: fov 50-56 o acercarlos a ±1,7.
- 26/12: la pupila atraviesa el párpado cerrado de la ballena: ocultarla si el ojo está cerrado.

## Métricas por tipo de vídeo
- 26/12, 6:40. Seguidores 449 (25/12, −1). Medidos con 34-38 h: CAP. 1 1.777 vistas, 14,5 s, skip 27,9 %, 0 envíos · truco del pie 4.589 vistas, 12,6 s, skip 38,7 %, 16 envíos (4,5 por 1.000 de alcance), 33 guardados. Con menos de 14 h (PROVISIONAL): CAP. 2 1.856 vistas, 14,5 s de 29,5, skip 28,1 %, 0 envíos · gag táperes 1.988 vistas, 9,5 s de 18,4, skip 39,4 %, 0 envíos · croqueta imposible 1.580 vistas, 10,4 s de 24,4, skip 32,3 %, 0 envíos. Pistas: los capítulos retienen (skip 28 %) pero no se envían; solo la calculadora con un resultado de la otra persona se envía (pie 16, aniversario 16, cumpleaños 27). El reto físico no se envió. Ninguno trae seguidores todavía.
- 25/12, 16:00: seguidores 450 (24/12, +2). Metricool aún devolvía los datos de la mañana para los reels del 24/12 (<24 h, provisional): capítulo 1.745 vistas, 14,6 s, 0 envíos; truco del pie 3.729 vistas, 12,6 s, 14 envíos (4,9 por 1.000 de alcance). Pista, no regla. El gag suelto en 3D se estrena hoy: sin datos.
