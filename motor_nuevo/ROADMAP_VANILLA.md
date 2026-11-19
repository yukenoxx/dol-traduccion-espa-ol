# Roadmap — DoL vanilla 0.5.13.8 bien traducido

Estado al 15/11: 99,2 % de palabras en español, 98,8 % de pantallas sin inglés, 99,8 % sin español roto (bot), 0 errores.
Problema principal que queda: frases que se entienden pero suenan a inglés o cortan el ritmo, sobre todo en combate.

## Fase 0 — En curso
- [ ] Revisión de calidad de TODO el vanilla con Qwen (119.588 líneas, ~40-50 h, auditoría automática cada 1h30).
- [ ] Al terminar: rearmar, revisar código, Node, bot de 10 min.

## Estado 17/11 noche
- Fase 0: HECHA. Fase 1: muestra de 100 líneas HECHA (~61 bien / 25 raras / 14 mal), bot de combate ampliado (todas las frases, 2 enemigos) HECHO; bot por zonas PENDIENTE.
- Fase 2: inglés y frases rotas de combate cerrados (bot: 0 malas; tentáculos en español); falta repaso fino de concordancia en acciones del jugador ("tú cubre", "de de").
- Medición final: partida 677 pantallas, 99,7 % palabras en español, 96,8 % pantallas sin inglés, 100 % sin rotas; combate 8 peleas / 83 turnos, 0 frases malas.
- Lo que queda es calidad de estilo línea por línea (~25 % suena rara): no se arregla con reglas, requiere otra pasada de revisión.


## Estado 18/11 (roadmap terminado en lo medible)
- Fase 1: HECHA. Bot por zonas (12 zonas, 98,2-100 % palabras: templo 98,2, escuela 98,6, prisión 99,2, resto 99,6-100); lo que salió en inglés se arregló (apodos de Avery, enlace "Reject su offer").
- Fase 2: HECHA. Acciones del jugador ("tú cubre" -> "Cubres", "de de"), descripciones de PNJ (pechos/strap-on) al mostrarlas, doble penetración, apodos.
- Fase 3: HECHA la pasada línea por línea de las pantallas que más se ven (calles, orfanato, escuela, parque, playa, templo, pub, museo, burdel): ~200 correcciones.
- Fase 4 (parcial): género del jugador en la narración y en lo que le dicen los PNJ (<<po>>), "Hijo mío" -> "Hij<<po>> mí<<po>>", 1.100 expresiones/either/pluralise en inglés traducidas.
- Medición final (bots): partida 695 pantallas, 99,6 % palabras en español, 99,3 % pantallas sin inglés, 100 % sin rotas, 0 errores; combate 80 turnos, 0 frases malas.
- Lo que NO se puede cerrar con reglas: el estilo de fondo de la traducción automática (~25 % de líneas suenan raras en la muestra al azar). Solo mejora con más revisión a mano, zona por zona.
- Fase 5: falta empaquetar (preparar_repo + filtrar_repo_vanilla + prueba de paridad) y subir a GitHub con el usuario presente. NO al Discord de DoL Modding.

## Fase 1 — Medir (PRIORIDAD elegida por el usuario 15/11: primero tras la Fase 0)
1. Muestra de 100 líneas al azar clasificadas en: correcta / se entiende pero suena rara / mal. Da el número real de calidad.
2. Bot de combate: cientos de turnos, junta las frases rotas o raras y las ordena por frecuencia.
3. Bot por zonas (orfanato, escuela, calles, trabajo, bosque…) para ver dónde está lo peor.

## Fase 2 — Combate (lo que más corta el ritmo)
1. Arreglar las 50 frases de combate más frecuentes que salgan del bot (reescribir las piezas en español con concordancia).
2. Descripciones de enemigos ("la persona con sobrepeso mujer"): orden y artículo en español.
3. Partes del cuerpo y adjetivos que cambian de género ("tu verga erecta" / "tu pene erecto") en todas las acciones.
4. Varios enemigos a la vez (plural: "ellos/ellas", verbos en plural).
5. Menú de acciones del jugador (textos de los botones de combate).

## Fase 3 — Lo que más se ve fuera del combate
1. Orfanato, Bailey y Robin (inicio del juego).
2. Escuela: clases, profesores, casilleros, Whitney.
3. Trabajos frecuentes: café de Sam, burdel, granja.
4. Ropa: pie de ropa, ropa mojada o rota, tienda de ropa.
5. Barra lateral, menús, hazañas y ajustes (ya bastante bien; repaso final).

## Fase 4 — Pulido de voz y coherencia
1. Voz de los personajes principales (Whitney, Kylar, Robin, Eden, Avery…): que cada uno hable siempre igual.
2. Términos que se repiten en todo el juego (lista fija: pureza, excitación, control, atractivo…).
3. Juegos de palabras y modismos británicos que Qwen tradujo literal.

## Fase 5 — Cierre y publicación
1. Bot largo (1-2 h) + medición final de calidad.
2. Empaquetar el ZIP del vanilla y el LEEME con la lista de cambios.
3. Publicar (decisión tuya) y abrir canal de reportes de la comunidad.
4. Después: mod de ModLoader con la traducción separada del juego.

## Siempre (en cada armado)
- Revisión de código + Node; no empaquetar si alguno falla.
- Cada captura que llegue se convierte en un patrón y se arregla en todo el juego.
