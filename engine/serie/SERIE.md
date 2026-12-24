# SERIE "PACO Y LA CIUDAD" — biblia y manual (desde 24/12/2026)
Carlos validó el capítulo 1 el 24/12: sustituye a los 3 reels diarios. Un capítulo al día.

## Qué es
Mini serie de comedia y tensión en 3D. Paco (obrero: casco amarillo, bigote, bufanda roja, chaleco) construye la ciudad y cada día le cae un lío. Carlos rechazó los vídeos anteriores porque "no me los trago, me falta chicha": prohibidas las diapositivas, tarjetas, emojis sueltos y la voz leyendo sobre un fondo.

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
- CAP. 2 (25/12): OBLIGATORIO enseñar si Paco aguanta, en los primeros 10 s. Todos salen bien.
