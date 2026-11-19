# Motor nuevo: traducir el código de los pasajes (no la pantalla)

Decisión del usuario 2026-11-07. Meta: parche en español pulido antes de fin de año.

## Por qué
El motor de Codex (armado/motor/runtime.js) traduce el texto ya dibujado en pantalla, trozo por trozo.
El juego corta las frases con macros (<<he>>, <<his>>, <<person>>), así que salen frases rotas
("ella portapapeles", "Capturas de Bailey"), no conoce el género del jugador y suma ~60 ms por escena.

## Idea
Traducir el **código fuente** de cada pasaje al armar el juego, dejando las macros en su lugar:
`<<He>> jots something on <<his>> clipboard.` → `<<He>> anota algo en <<his>> portapapeles.`
y que las macros de pronombres impriman en español (widgets <<he>>/<<his>>/... sobrescritos para devolver él/ella/su).
El juego queda igual de rápido que el original (no traduce nada al jugar).

## Tamaño medido (medir_fuente.py)
- 16.613 pasajes (485 de widgets), 160.474 líneas con texto, 2,29 M palabras.
- JavaScript: ~261 mil palabras en cadenas.

## Plan
1. **Reensamblar con el diccionario actual** (sin Qwen): cada línea se parte por sus macros en los mismos
   fragmentos que Codex extrajo; se busca cada fragmento en el diccionario revisado (revisor.db + forzar.json)
   y se vuelve a armar la línea en español con las macros intactas. Medir cobertura.
2. **Qwen solo donde hace falta**: líneas donde una macro corta la oración (pronombres, <<person>>, <<print>>)
   → Qwen recibe la línea inglesa completa + el borrador español con macros y devuelve la línea corregida
   (mismas macros, mismo orden de etiquetas). Validación automática: mismas macros/HTML/variables que el original.
3. **Macros de idioma**: sobrescribir widgets de pronombres y descripciones (<<he>>, <<his>>, <<him>>,
   <<person>>, <<beasttype>>, <<girl>>, nombres de ropa...) para que devuelvan español con género.
   Género del jugador: <<if $player.gender...>> o un widget <<a "o" "a">> para adjetivos.
4. **JavaScript**: cadenas visibles (setup, opciones de combate, tiendas) con el mismo método.
5. **Armado**: HTML original + pasajes traducidos (sin runtime.js). Prueba con bot_jugar.js (detector de
   español roto) y medición de velocidad (_pruebas/medir_velocidad.js).
6. Reutilizar para DoL vanilla y cada actualización: solo líneas nuevas/cambiadas.

## Avance
- 2026-11-07: `reensamblar.py` (paso 1) rearma los 16.613 pasajes con el diccionario actual: **95,1 % de las
  palabras ya quedan en español** con las macros intactas (2,17 M de 2,28 M). Faltan 5.790 trozos distintos
  (lista en salida/faltan.json; parte son restos de macros anidadas que el separador aún corta mal).
  Siguiente: (a) mejorar el separador de macros anidadas; (b) que las macros de pronombres y personas impriman
  español (widgets en español); (c) Qwen para las líneas donde una macro corta la oración; (d) armar un HTML de
  prueba sin runtime.js y medir con el bot.

## Convenciones de macros en español (paso 2; Qwen escribe las líneas con estas reglas)
Los widgets del juego se reescriben en sus propios pasajes (los de etiqueta `widget`) para que impriman español.
- `<<he>>/<<He>>` (y b/p/nnpc_/child/farm_): "él/ella/elle/eso". En español el sujeto casi siempre se omite:
  Qwen puede QUITAR `<<He>>` cuando el verbo ya lo indica ("<<He>> smiles." → "Sonríe.").
- `<<his>>/<<His>>`: SIEMPRE se reemplaza por "su"/"sus" literal (el posesivo no depende del género).
- `<<him>>`: objeto. Macros nuevas `<<lo>>/<<Lo>>` (lo/la/le/lo) para clítico: "You kiss <<him>>" → "<<Lo>> besas".
  Tras preposición: `<<él>>` ("con <<él>>").  `<<himself>>` → "se"/"sí <<mismo>>" según la frase.
- Concordancia con el PNJ actual: `<<o>>` imprime o/a/e ("cansad<<o>>"), `<<un>>` un/una, `<<el>>` el/la,
  `<<del>>` del/de la, `<<al>>` al/a la.  Con el jugador: `<<po>>` o/a según su género ("estás cansad<<po>>").
- `<<person>>`: imprime "mujer delgada" / "hombre corpulento" (sin artículo; adjetivo concordado).
  "a <<person>>" → "<<un>> <<person>>"; "the <<person>>" → "<<el>> <<person>>".
- `<<persons>>`: imprime "de la mujer delgada" / "del hombre corpulento": "the <<persons>> hand" → "la mano <<persons>>".
- `<<girl>>` chica/chico, `<<beasttype>>` perro/perra..., partes del cuerpo (`<<penis>>` pene, `<<pussy>>` vulva,
  `<<breasts>>` senos/pecho...) con género y número FIJOS por widget para que la concordancia sea estable.
- 2026-11-07 (tarde): separador de macros anidadas (96,3 % palabras); enlaces/botones dentro de macros traducidos
  (39.166; faltan 724). widgets_es.py: pronombres en español (35 widgets), <<person>>/<<persons>> con
  setup.es.persona (es_setup.js + adjetivos_personas.json), macros nuevas <<lo>>/<<o>>/<<un>>/<<el>>/<<del>>/<<al>>
  por familia y <<po>>/<<pun>>/<<pel>> para el jugador. armar_nuevo.py arma _motor_nuevo.html: el juego arranca SIN
  el motor de Codex, 77 ms por escena (original ~110). Qwen (qwen_lotes.py) traduciendo 2.772 trozos faltantes.
  Pendiente: textos del JavaScript (encabezados "Places of interest", muebles, clima...), enlaces con plantillas `...`,
  y la pasada de Qwen sobre las ~60 mil líneas con macros (artículos "Los enfermero", "del su").
- Paso 3 preparado: lineas_qwen.py → 52.393 líneas distintas con macros en medio (1,23 M palabras) + 7.888 con bloques
  <<if>> (aparte). Antes de Qwen: prepasada determinista (<<his>> → su/sus según el plural inglés, etc.) y filtrar las
  líneas que ya quedan bien, para bajar las ~14-20 h de generación. Lanzar de noche con qwen_lotes adaptado
  (validar que se conserven las macros que no son de texto, HTML y variables).
- 2026-11-07 (noche): <<set>> NO se traduce en el código (el juego usa esas cadenas como claves: rompía la partida);
  JavaScript tampoco por ahora (rompía la carga; armar_nuevo.py lo hace solo con CON_JS=1). En su lugar,
  es_runtime.js: traductor mínimo de respaldo en pantalla, solo coincidencias exactas (12.932 entradas: textos
  "display" de Codex, manual_es, prendas, logros). Prototipo sin errores desde partida nueva: 65 ms por escena.
  Pasada grande de Qwen (corregir_lineas.py --qwen) corriendo: 43.533 líneas, ~0,6 lín/s, ~20 h.
  Al terminar: integrar salida/lineas_es.json en el armado (reemplazar cada línea en su pasaje) y medir con el bot.
- 2026-11-08: pasada grande terminada (39.887 aceptadas, 3.481 rechazadas). auditar_lineas.py: arregla artículos fijos
  delante de <<person>> (6.084; <<personN>> va antes del artículo porque solo fija el NPC) y marca sospechosas
  (adjetivos sin <<o>>, "Los <<person>>", "se X <<himself>>"). Segunda vuelta de Qwen (corregir_lineas.py --rehacer
  salida/revision2.json, prompt REVISION): 15.118 líneas = sospechosas + rechazadas + las deterministas (armadas por
  pedazos, con inglés suelto). Copias: lineas_es_qwen1.json (tras la pasada), lineas_es_audit1.json (tras la auditoría).
  Bot 400 pantallas sin errores, pero 83,9 % de palabras en español: falta todo el texto de combate (acciones armadas
  como claves _leftaction["..."] — 446 plantillas en acciones.py, traducidas por Qwen y aplicadas en es_runtime.js solo
  dentro de <label>) y descripciones de combate de widgets/JS ("slender bum", "wild male wolf", "The lean man's").
  armar_nuevo.py separa variables pegadas a palabras ("$worn.legs.nameexponiendo").
  Velocidad comparable (partida nueva, 11 escenas x2, mismo momento): original 75 ms, motor nuevo 90 ms, parche actual 202 ms.
- 2026-11-08 (mañana): partes del cuerpo del jugador en español con concordancia (setup.es.cuerpo/lewd en es_setup.js;
  armar_nuevo.py cambia el final de bottom/penis/pussy/genitals/breasts/nipple(s)/lewdness). Sustantivos de género fijo:
  pene/pito/miembro, vagina/vulva/concha/rajita, culo/trasero, pechos/pezones. Plantillas de combate: 81 con huecos
  + el resto exactas. Bot 400 pantallas: 95,5 % de palabras en español (antes 83,9 %); queda el texto de combate
  armado en widgets con <<if>> y en JS ("The mujer de cuerpo...", "te muerde tu pezones", "tu calzones").
  Guardas nuevas en armar_nuevo.py: esqueleto_ok (mismas comillas `, mismo final `, / )>> que el inglés, sin basura
  JSON de Qwen; rompía el museo) y separar_vars solo si el nombre pegado no es una variable real ($enemyhealthmax).
  _pruebas/sintaxis.js: compila todas las expresiones de <<set>>/<<if>>/<<print>>... (sin ejecutar): 0 fallas nuevas
  frente al original (2.567 falsos positivos iguales en ambos).
- 2026-11-08: plan completo acordado con el usuario (sin atajos): 1) líneas con bloques <<if>> (lineas_qwen.py --bloques
  → salida/lineas_bloques.json, 10.533 líneas, 213 mil palabras; corregir_lineas.py --entrada lineas_bloques.json --todas,
  prompt BLOQUES; validación nueva: orden de macros de control, esqueleto_ok, «» → ", <<= either()>> traducible),
  encadenado tras revision2 con encadenar_bloques.sh (respaldo salida/lineas_es_rev2.json); 2) narración de combate
  (566 pasajes de widgets, 173 mil palabras: generadores en orden español, <<combatpersons>> etc.); 3) textos de JS
  (~54 mil palabras, plantillas en pantalla); 4) pruebas con bot y capturas. Estimado 9-12 días.

## 2026-11-08 (tarde) — combate y filtros nuevos
- Qwen metía `<<lo>>` (lo/la) donde iba "su" o como sujeto (1.229 líneas) y usaba "follar": `corregir_lineas.lo_ok` rechaza
  más `<<Xlo>>` que `<<Xhim>>` del inglés; `latam()` cambia follar->coger, vosotros->ustedes. armar_nuevo prueba versiones
  anteriores (rev2, audit1, qwen1) antes de caer al borrador.
- Combate: `<<He>>` (primera mención), `<<combatperson>>`, `<<combatpersons>>`, `<<beasttype>>` imprimen español
  (setup.es.elPersona / bestia / tipoEs / de). "The $NPCList[_n].fullDescription" -> `<<print setup.es.elNpc(...)>>`.
  "a el"/"de el" se contraen al renderizar (setup.es.contraer en :passagerender). 79 adjetivos de bestias en setup.es.bestiaA.
- Cola de la gráfica: revisión (revision2.log) -> bloques (bloques.log) -> reintento <<lo>> (reintento_lo.log)
  -> huecos (huecos.log: 10.758 líneas que empiezan/terminan con macro, "<<He>> smiles at you.", 6.784 van a Qwen).
- NO usar `corregir_lineas.py --contar` mientras corre una pasada (reescribe lineas_es.json).

## 2026-11-08 (noche) — revisión 2 terminada y validada
- revision2: 15.118 líneas, 12.494 aceptadas (respaldo salida/lineas_es_rev2.json). Rearmado: 53.275 líneas Qwen.
  sintaxis.js: 2.567 = original (0 fallas nuevas). Muestras: corrige "su" sin sustantivo, "sus ropa", artículos.
- latino.py: vosotros -> ustedes con tabla exacta (raíces: encontráis->encuentran, os+verbo->se, os objeto->los/les,
  infinitivo+os, imperativos -ad/-ed), aplicado en armar_nuevo a TODO el texto fuera de macros (+ latam: folles->cojas).
  Quedan 0 formas de vosotros/follar en el HTML.
- Sobrantes vistos: pantalla de inicio "WELCOME TO DEGREES OF LEWDITY", pestañas Basic/Random/Character Creation/Gallery/
  Export/Import Settings, "derepresentados" (se arma en pantalla, no está en el código).
- Bot 12 min (partida nueva, 4 perfiles, 751 pantallas, 58 pasajes): 0 errores, 95,5 % palabras en español
  (normal 98,5, corrupta 98,8, hombre 98,7; "pura" se atascó en Forest Shop: textos de JS en inglés,
  "In stock from", fechas, requisitos de prendas). Combate (Tutorial): "tu calzones lisos" (prenda plural con "tu"),
  "su izquierda mano" (orden del adjetivo), "polla" (¿verga en latino? preguntar), "Eres tan lindo chica".
- Vocabulario (usuario 2026-11-08): polla -> verga (pollas->vergas, chupapollas->chupavergas) en latam(); se aplica también al respaldo en pantalla y a las acciones de combate.
- Decisión usuario 2026-11-08: al terminar, empaquetar la traducción también como mod de ModLoader (datos separados: pasajes_es, lineas_es, widgets, es_setup.js, es_runtime.js).
- 2026-11-08 13:30: la pasada de bloques recibía 1.534 líneas SOLO CÓDIGO (macros abiertas en varias líneas: `<<set setup.pregnancy to {`)
  y Qwen tradujo `to`->`a` en 21 (rompió setup.pregnancy: error "typesEnabled" en <<effects>> en todas las calles).
  Arreglo: solo_codigo.py (filtra la entrada: bloques 10.533->8.999, huecos 10.758->10.173; respaldos *_completo.json),
  codigo_igual() en la aceptación de corregir_lineas y en armar_nuevo. sintaxis.js NO lo detecta: usar revisar_armado.py
  (macros abiertas idénticas al original) después de cada armado.
- Vigilancia de Qwen: revisar_qwen.py (marca texto agregado/omitido, nombres, números, inglés, España; vetadas.json)
  programado cada 30 min en la sesión. Cola retomable: cola_qwen.sh / PARAR_QWEN.bat / SEGUIR_QWEN.bat (salida/cola.log).
- etiquetas_es.json: 186 etiquetas de botones/notas/diálogos traducidas a mano; armar_nuevo traduce el 1er argumento de
  settingsTabButton/numberStepper/button/link/note/gagged_speech/option(con valor) -> 612 etiquetas.
- es_setup.js concordar(): "tu calzones"->"tus", "su izquierda mano"->"su mano izquierda" en pantalla.
- Patrón Qwen (bloques): tras `<<case N>>` borra la comilla de apertura del diálogo (o la de cierre). armar_nuevo ya descarta versiones con distinto número de comillas; al próximo arranque de la cola, agregar lo mismo a la aceptación de corregir_lineas (hoy se pierden esas líneas al armar).
- Acciones de combate revisadas a mano (acciones_manual.py -> salida/acciones_es.json; viejo en acciones_es_viejo.json):
  446/446, infinitivo, "su {n}" para posesivos, pussy=vagina (antes salía "polla"), Fuck=Coger, colores de pelo corridos
  arreglados (Brown=Café). Las sin huecos mandan sobre el diccionario del respaldo. hers/theirs = 'pos', _pron = 'obj'.
- es_runtime.js aplica la concordancia (tu->tus, lado) también a lo que traduce en pantalla después del render.
  OJO: setup.es.concordar ya existía (adjetivos); la de pantalla es setup.es.concordarTexto.
- Pendiente vocabulario: "correrse" (España, eyacular) -> "venirse" en latino (te estás corriendo, me corro, córrete...). Revisar contexto: "se corre" también puede ser moverse. Preguntar al usuario si "venirse" le parece bien.
- Al reiniciar la cola, prompt: "conserva cada comilla aunque el diálogo abra o cierre en otra línea" y "nunca vosotros/os". latino.py ya convierte -áis/-éis regulares al armar (NUEVOS lista los que cayeron al respaldo: revisar raíces).
- 2026-11-08 tarde: público de cámara: setup.es.audiencia() + lineas_manual.json (líneas a mano que mandan sobre Qwen);
  widgets de pronombres a*/pcGenderher/bhisnext en español (widgets_es: familia 'a', ESPECIALES, <<print "his">>).
- Etapa 4 de la cola (restante.json, hacer_restante.py): 5.647 líneas que seguían en inglés (diálogos de widgets, elementos
  de listas <<print [..]>>, texto sin macros), 59 mil palabras. Validación nueva literales_ok (bordes `"..."`, de listas).
  armar_nuevo ya aplica líneas sin macros si están en lineas_es. cola_qwen.sh se reemplazó por renombre (la corrida actual
  sigue con el script viejo; la etapa 4 entra al relanzar con SEGUIR_QWEN.bat).
- Vocabulario (usuario 2026-11-08): correrse -> venirse. latino.venirse() en el armado (formas pronominales, perfecto, infinitivo, imperativo); no toca "se va corriendo", "se corre a un lado", "se corre la voz".
- 2026-11-08 16:40: SEGUIR_QWEN.bat ahora lanza la cola SIN ventana (el usuario cerró la ventana sin querer y se cortó). PARAR_QWEN.bat excluye powershell al buscar procesos.
- 2026-11-09 madrugada (turno nocturno): js_manual.json (textos del JS traducidos a mano, aplicados solo dentro de su
  objeto: setup.specialClothesSets text/hint = 106; salidas de clothingWarmth). es_setup.js: getFormattedDate en español
  ("el 21 de octubre"), formatList con "y"/"o". Probado en la tienda del bosque: sin errores, sintaxis 2567.
  OJO: entrar directo a "Forest Shop" con Engine.play falla también en el original ($gwylanSeen undefined): artificial.
- 2026-11-09 02:00: etapa 5 de la cola: descripciones de ropa/objetos (hacer_descripciones.py -> salida/descripciones.json, 1.105, 8.354 palabras); armar_nuevo las aplica solo a valores description: "..." del JS. La corrida que empezó a la 01:09 usa el script con 4 etapas: hay que relanzar una vez para la 5.
- 2026-11-09 02:30: js_manual "literales" (literales exactos dentro de una función con ancla): schoolTerm -> "El trimestre escolar empieza el lunes 5 de septiembre." Probado.
- 2026-11-09 03:00: <<add_link>> agregado a las macros con etiqueta traducida (Travel -> Desplazamientos, Alternate Routes -> Rutas alternativas): 649 etiquetas. Etapa 2 (reintento lo) con muchos rechazos: normal, son las difíciles.
- 2026-11-09 03:25: el bash lanzado sin ventana no tenía /usr/bin en el PATH (cp/touch/date fallaban: sin respaldos ni etapa_*.ok). Arreglado con export PATH en cola_qwen.sh (rige al relanzar). etapa_bloques.ok y etapa_lo.ok creados a mano; respaldo salida/lineas_es_bloques_lo.json. Al terminar la corrida actual, crear a mano etapa_huecos.ok y etapa_restante.ok antes de relanzar para la etapa 5.
- 2026-11-09 03:55: Qwen deja en inglés los diálogos dentro de `...` (listas): agregado al prompt (rige desde la etapa 4, que carga corregir_lineas de nuevo).
- 2026-11-09 04:00: etapa 6 (hacer_reintento_ingles.py + --rehacer): reintenta líneas que quedaron iguales al inglés. Ahora 147; crecerán con las etapas 3-4. Marcas a crear a mano tras la corrida actual: etapa_huecos.ok y etapa_restante.ok.
- 2026-11-09 04:20: armar: reparar_comillas también quita la comilla final que Qwen agrega a diálogos que siguen en la línea siguiente; he_ok rechaza <<He>> cambiado por <<El>> ("el te ayuda"). Armado: 70.154 líneas Qwen, sintaxis 2567, 0 cambiadas.
- 2026-11-09 05:30 IMPORTANTE: el diccionario de Codex (pasajes_es) había traducido código dentro de pasajes: "let" -> "deja"
  en <<script>> (Cosmetics Store Widgets), "throw" -> "lanza", claves "lower:" -> "inferior:", valores "soft"/"tangerine".
  armar_nuevo ahora restaura las líneas JS (solo_codigo.es_js) y el contenido de todo <<script>> desde el original
  (10 líneas + 5 bloques). La etapa 4 de Qwen recibió ~600 líneas de JS (restante) y tradujo 123 ("traits":["dolor"]):
  el armado las descarta (es_js) y hacer_reintento_ingles las excluye. revisar_armado.py ahora también compara las
  líneas JS de los pasajes (queda 1 falso positivo: 'snarls: "You shouldn't have resisted').
- 2026-11-09 06:00: la sintaxis subió a 2573 (6 fallas nuevas): Qwen tradujo and/or en condiciones partidas
  (<<if ... and\n ...>>), metió comillas dentro de diálogos de listas (<<set _hello to [\n"..." Pausa. "..."\n]>>) y una
  línea perdió ">>" (Widgets speech-Avery quedaba con 1 macro multilínea en vez de 77). Arreglos en armar_nuevo:
  lineas_logica (líneas de if/elseif/run partidos = original), macros_multilinea + esqueleto_js (fuera de cadenas el código
  debe ser idéntico, si no va el original: 18), líneas con distinto número de << >> -> original (137), y si igual no
  cuadra el pasaje va en inglés (solo "Chef Opening Gwylan"). Sintaxis de vuelta en 2567. revisar_armado.py también
  revisa las condiciones partidas.
- 2026-11-09 06:25: etapas 1-4 terminadas (huecos/restante marcadas a mano). Etapa 5 relanzada con GLOSARIO de ropa y joyas en el prompt (aretes, de botón, quilates, aguamarina...): la primera tanda decía "Pendientes de perla", "acuario". Etapa 6 tendrá ~500 líneas.
- 2026-11-09 06:50 COLA COMPLETA (6 etapas). Armado final: 75.420 líneas Qwen + 1.232 descripciones; revisar_armado 0 cambios;
  sintaxis 2567; bot 7 min: 436 pantallas, 0 errores, 98 % palabras en español (normal 99,3, pura 100, corrupta 98,
  hombre 91), 95,2 % pantallas sin español roto. Pendientes vistos: nombres de peinados en el espejo ("All Down",
  "Braid Left": son claves, traducir solo en pantalla), acciones de masturbación del jugador ("Fondle your penis",
  "Pull down your plain panties"), "tu calzones"/"su derecha mano" en combate (es_runtime ahora también corrige
  texto suelto agregado por <<replace>>), artículos "un mujer"/"el mujer" en Lake Couple, "Sirris ... él up to".
- 2026-11-09 07:05: acciones de masturbación del jugador (function masturbationActionsHands, 68 textos + plantillas `...`) en js_manual literales; setup.es.nomPrenda() para nombres de prendas dentro de plantillas JS. El juego arranca, sintaxis 2567. Pendiente: nombres de peinados del espejo (claves), artículos "el mujer" en Lake Couple.
- 2026-11-09 07:30: pantalla_manual.json (exacto en pantalla vía es_runtime): 122 nombres de peinados del espejo + encabezados Hair/Makeup/Fringe/Hide Mannequins. Probado en Simple Mirror. Visto: "Miras dentro de las mirror. A alegre chica te miras", "Poner los pendientes" (España: aretes; ojo que "pendientes" también es "por hacer").
- 2026-11-09 07:50: espejo (mirrorMenu): 6 líneas a mano en lineas_manual.json -> "Te miras en el espejo. Una chica alegre te devuelve la mirada." Widget nuevo <<pUn>> (Un/Una según el jugador). Probado.
- 2026-11-09 08:20: setup.es.articulos (en concordarTexto y en es_runtime al traducir un nodo): "un mujer" -> "una mujer", "el chica" -> "la chica", "al chica" -> "a la chica", "una hombre" -> "un hombre", saltando nodos vacíos que dejan <<generate2>><<person2>>. Bot 5 min: 315 pantallas, 0 errores, 99 % sin español roto.
- 2026-11-09 mañana (usuario despierto, "sigue tú"):
  * 675 pasajes donde el diccionario perdió/juntó líneas se rearman línea por línea desde el original (Chef Opening
    Gwylan ya no queda en inglés).
  * Líneas de Qwen que el borrador no encuentra (dentro de either(...) de varias líneas) se aplican por posición:
    +4.753 -> 81.690 líneas Qwen. Sintaxis 2567, revisar_armado 0.
  * pantalla_manual: 63 nombres de tentáculos ("thick tentacle" -> "tentáculo grueso", son claves: solo pantalla),
    ranuras de ropa ("under lower"), aretes en vez de pendientes. formatList traduce nombres de prendas en listas.
- 2026-11-09: widget npcRevealText reescrito en español (setup.es.revelar + PERSONA): "revelando su vagina húmeda", "revelando el pecho del hombre corpulento". Concordancia: artículo/"tu" solos en su nodo y sin espacio (<<pUn>>, <<nipples>>) ahora se corrigen. Bot 10 min antes de esto: 601 pantallas, 0 errores, 98,6 % palabras, 97,7 % sin roto.
- 2026-11-09 mediodía: bot 6 min tras npcRevealText: 364 pantallas, 98 % palabras; 2 "errores" no causados por la traducción (Storm Drain Entrance sin enlaces cuando $bus no está en la lista: igual en el original; Tutorial forzado). Pendientes vistos: acción "Push his face off your pussy" (falta en acciones), prenda "riding trousers", nombres de anillos "0.1ct Diamond ring" (joyería), "la cara del del hombre".
- 2026-11-09 tarde: acción "Push/Take his face off your pussy/penis" (20 combinaciones en pantalla_manual), prendas que faltaban (Victorian maid, G-string, collar de Whitney, riding trousers, colgantes solitario) en setup.es.prendas, patrones de joyería en es_runtime ("0.5ct Ruby ring" -> "Anillo de rubí de 0,5 quilates"), "del del"/"a al" -> "del"/"al".
- 2026-11-09 tarde: bot 8 min: 485 pantallas, 99,1 % palabras en español, 100 % pantallas sin español roto, 1 "error" (Storm Drain Entrance sin enlaces: igual en el original). Restos: "a light blue condom" (color de condón), "Draw attention to your culo esbelto", "Steal when ella not looking".
- 2026-11-09 tarde: textos de enlace [[texto|destino]] en inglés con macros (hacer_enlaces.py, 675) -> Qwen 628 ok; armar_nuevo los aplica por línea alineada solo al texto (17.904 reemplazos). Calidad irregular ("Camina hacia él Sam", "Agarra a <<lo>>"): revisar. Sintaxis 2567.
- 2026-11-09 prueba de 2 h, tanda 1 (30 min): 1.396 pantallas, 155 pasajes, 98,5 % palabras, 99,8 % sin roto, 1 error (Danube Tea Sex, por revisar). Arreglos: cock/dick -> verga (cuerpoN), adjetivos hefty/thick/average..., es_runtime traduce partes del cuerpo sueltas (setup.es.parte) y "a <color> condom", peinados en minúscula, "Your left/right hand is free.", colores sueltos.
- 2026-11-09 tanda 2 (19 min, cortada por bot atascado en combate): 1.161 pantallas, 99,1 % palabras, 99,9 % sin roto. Bot: prohíbe "Cambiar a acciones..." y sale si pasa 40 pantallas en el mismo pasaje. El blur de las pestañas de prueba es el aviso +18 del juego (gateBlur) que el bot cierra sin confirmar. Título del aviso traducido. Espejo: etiquetas de belleza/atractivo + patrones Posture/Bottom size.
- 2026-11-09 tanda 3 (30 min, bot sin atasco): 1.797 pantallas, 387 pasajes, 97,9 % palabras, 99 % sin roto, 3 errores (Storm Drain ya conocido; Forest Shop Entrance no se reproduce en partida limpia). Arreglos: 99 nombres de statDisplay.statChange + patrón "+ + X", "Sleep for N hours", raíces ("mossy root" -> "raíz musgosa"), The harpy, rose gold, Cowgirls and bullboys; effectsWater (ropa mojada/seca, 35 plantillas) con setup.es.tuPrenda/verboPrenda/adjPrenda/liquido. Visto: "Entra en el extraño edificio" (Entras), "Una rata chica" (chica rata).
- 2026-11-09 fin de la prueba de 2 h: tanda 4: 1.244 pantallas, 230 pasajes, 98,9 % palabras, 99,8 % sin roto. Total 4 tandas
  ~5.600 pantallas, 0 errores atribuibles a la traducción (Storm Drain igual en el original; los demás no se reproducen
  en partida limpia). Arreglos finales: breast/bottom/balls, big, partes del cuerpo con "and" (setup.es.cuerpo).
  VELOCIDAD: había subido a 150 ms/escena (original 55) por concordarTexto llamado por cada elemento agregado.
  Ahora se hace una vez por tanda (queueMicrotask, raíces sin repetir) y articulos compila sus regex una vez: 63 ms.
- 2026-11-09 noche: segunda_persona.py: líneas "You <verbo>" que el diccionario dejó en imperativo/3.ª persona -> 2.ª persona (1.059: "Chatea con Poppy" -> "Platicas con Poppy", "Mantén" -> "Mantienes", "Dile" -> "Le dices"). Prendas en pantalla con "Your"/adjetivo ("Tus calzones lisos", "calzones lisos expuestos"). Pistas de setup.specialClothes, abono verde, Ingredientes proporcionados.
- 2026-11-09 noche, bot 15 min: 841 pantallas, 150 pasajes, 98,5 % palabras, 98,6 % sin roto, 0 errores de traducción (Storm Drain y Tutorial forzado). Restos: vestidor escolar ("Wear Everyday", "are lying on the bench next to the lockers", "You were unable to find any ..."), acciones de anguilas con parte del cuerpo ("Sacar anguilas de tu virgin slit"), "Wrapped in sin.", "visible nipples" en lewdness compuesta, calamar ("You feel the squid tease").
- 2026-11-09 noche 2: vestidor (lineas_manual: ropa en la banca con setup.es.tuPrenda), patrones en pantalla: "Wear X" -> "Ponerte el conjunto «X»", "You were unable to find any ..." -> "No encontraste ...", "custom N clothes"; huecos de acciones con partes del cuerpo (anguilas: "virgin slit" -> "rajita virgen"); calamares en effectsWater (literales con comilla simple); lewd() acepta prendas ("pezones visibles y parte de abajo del traje de baño escolar").
- 2026-11-09 noche 2, bot 15 min: 867 pantallas, 184 pasajes, 0 errores, 98,8 % palabras, 99,5 % sin roto. Restos muy dispersos (máx. 5 veces): "Put on right hand" (joyería), "Only your plain panties give you a shred of decency", "ruined trousers", números en palabras ("twenty-seven"), acciones del perro ("Reach for su vagina").
- 2026-11-10 pulida final: censo 2.313 líneas en inglés (muchas código/claves) -> restante2.json 1.779 a Qwen (--rehacer). Números en palabras ("twenty-seven" -> "veintisiete"), "Put on right hand", ropa dañada (ruined/torn), partes de TF en listas ("orejas y cola"). patron() ya no devuelve null si un patrón no aplica.
- 2026-11-10: bot 45 min: 2.506 pantallas, 387 pasajes, 98,5 % palabras, 99,9 % sin roto, 12 errores. REALES encontrados y
  arreglados: "Moor Tear" (Qwen escribió "<<</if>>") y 3 condiciones <<if/elseif>> con "is"->"es", "or"->"o" (sintaxis 2570).
  Nuevos controles: solo_codigo.marcas_ok (sin <<< / >>> de más, mismas etiquetas de cierre) y logica_igual (macros de
  lógica idénticas) en la aceptación de Qwen y en el armado; además el armado repone por línea las macros de lógica
  alteradas (40, venían del diccionario). Sintaxis de vuelta en 2567. Errores de combate de las alcantarillas: entrada
  forzada ($NPCList sin generar), no de la traducción. Moor Tear con frases a mano (rasgarse/quedar en peor estado).
- 2026-11-10: bot final 30 min: 1.764 pantallas, 338 pasajes, 97,2 % / 93,3 % (bajó por Livestock Field River Rape). Causa: la regla "linea_desbalanceada" revertía a inglés líneas válidas donde Qwen quitó <<his>> (-> su). Ahora solo revierte si cambia el balance << - >>: 165 -> 41 líneas revertidas. Velocidad 45 ms/escena (original ~55). Sintaxis 2567. "knotted penis" -> "pene con nudo".
- 2026-11-10 cierre de la pulida: bot 20 min: 1.167 pantallas, 262 pasajes, 98,7 % palabras, 99,7 % sin roto, solo Storm Drain (igual en el original). Restos dispersos (máx. 2 veces). LISTO para prueba humana y empaquetado (publicar lo decide el usuario).
- 2026-11-10 prueba humana (personaje varón), arreglos de las capturas: estado del enemigo con género (setup.es.parecer),
  panel Social (191 literales) y Características (34 habilidades), pie de ropa en español ("Llevas un vestido..."),
  botones de la barra sin comillas (<<button JOURNAL>> -> DIARIO...), "Tip:" -> "Consejo:" y 172 consejos traducidos a mano
  (hacer_tips.py), recordatorios de questmarkers.js (hacer_eventos.py, ancla "const events = ["), día de la barra ("Dom"),
  títulos del panel de relaciones (setup.es.titulo: "el huérfano"/"la bravucona"), nombres de barras (Lujuria, Respeto...)
  y loveAlias (Amor/Respeto/Afecto/Interés; patrón "Robin's Amor" -> "Amor de Robin"). pasaje_literales ahora se aplica
  DESPUÉS de restaurar <<script>> (las barras de relación estaban dentro de uno). revisar_armado descuenta pasaje_literales.
  Género del jugador: 36 frases que la traducción dejó en femenino fijo ("una chica guapa como tú", "fuiste atacada",
  "niña") -> <<po>>/<<pun>>/<<pel>> (hacer_genero_pc.py); <<girl>>/<<woman>>/<<lass>>/<<girlfriend>> imprimían inglés ->
  chico/chica, hombre/mujer... Testículos: "nueces" -> huevos/testículos (widgets testicle(s), glans). "Su el rostro",
  "Sus ella respiraciones": concordarTexto quita artículo/pronombre tras posesivo.
  Combate: hisselect en español imprime siempre "su" (antes "Robin's" -> "De Robin vagina"); el armado convierte
  "la boca de <<their X>>" -> "<<their X>> boca" (206). 58 líneas <<set _otheraction/_youraction to "...">> traducidas a
  mano (hacer_combate_set.py) y reaplicadas al final del armado (las protecciones de lógica las devolvían al inglés), más
  las 30 de "ruthlessly fucked" que Qwen dejó con "cagado"/"peneles". Capturas: Robin jugando ("<<lo>> miras jugar",
  "absort<<o>>"), flaunt de Robin, "cariños<<po>>", casilleros ("santit<<po>>"), "Provocar debajo de la mesa".
  PENDIENTE conocido: <<hes>> ("he's") seguido de adjetivo sin verbo ("ella tan absorto"): ~200 casos repartidos.
- 2026-11-14 DoL VANILLA 0.5.13.8 (carpeta "Degrees of Lewdity"): medir_otros.py -> ya cubierto 92 % de palabras
  (New World 86 %, X-Change 64 %; los tres sobre vanilla 0.5.13.8). armar_nuevo.py y revisar_armado.py aceptan
  <original.html> <salida.html>; los pasajes que cambiaron respecto de DoLPlus (3.148) se arman línea por línea (no se usa
  pasajes_es.json del Plus). Salida: "Degrees of Lewdity/Degrees of Lewdity - Espanol.html". revisar_armado 0 (salvo un
  [[Next]] -> [[Siguiente]] legítimo), sintaxis 2282 = original. Bot 6 min ANTES de Qwen: 611 pantallas, 98,4 % palabras,
  0 errores. Cola Qwen etapa 7: salida/vanilla_qwen.json (7.206 líneas, 5.823 pendientes, ~2,5 h). Respaldo de la
  memoria antes: salida/lineas_es_antes_vanilla.json. Servidor de prueba "vanilla" (puerto 8612, _pruebas copiado).
  Al terminar: rearmar vanilla, revisar, bot. Restos que no van por Qwen (los arma JavaScript): enlaces del bosque y
  páramo ("Go deeper into the moor (", "Search nearby ("), "Juices leak from your", "Only your plain panties...".
- 2026-11-14 tarde: vanilla 0.5.13.8 terminado en primera versión. Qwen etapas 7-9 (5.823 + segunda vuelta). Reglas latinas nuevas en corregir_lineas.latam (coche→auto, maletero→cajuela, crío→mocoso, ordenador→computadora, quid→libras). Arreglos: macros multilínea de más de 5.000 caracteres se ignoran (error del juego "<<ejacstat><<set ...>>>" dejaba en inglés la narración de eyaculación), PLUS_LIN (borrador de DoLPlus para líneas iguales en pasajes cambiados), enlaces de viaje bosque/páramo, masturbationEffects (35 textos JS), brotes del jardín. Bot final: 951 pantallas, 98,9 % palabras, 99,7 % sin roto, 1 error conocido. Detalle y restos en PENDIENTES_VANILLA.md. DoLPlus rearmado con todo esto (revisar 0); no reempaquetado.
