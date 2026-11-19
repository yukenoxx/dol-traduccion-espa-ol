# Degrees of Lewdity 0.5.13.8 — Traducción al español latinoamericano

Traducción de fans del juego **Degrees of Lewdity** (de [Vrelnir](https://vrelnir.blogspot.com/)) al español latinoamericano,
junto con el sistema que la arma y la valida. El juego original y todo su contenido pertenecen a Vrelnir; este proyecto
solo cambia el texto al español. Contenido para adultos: todos los personajes son mayores de 18 años.

## Jugar

Descarga el ZIP de la sección **Releases**, descomprímelo y abre `Degrees of Lewdity - Espanol.html` con el navegador.
Es el juego completo; no necesitas la versión en inglés. Para pasar una partida del inglés, usa *Guardar en archivo* allá
y *Cargar desde archivo* aquí.

Estado: se puede jugar y entender todo. En pruebas automáticas (695 pantallas de partida y cientos de turnos de combate)
el 99,6 % del texto sale en español y sin pantallas rotas. Todavía pueden aparecer frases que suenan raras o algo en
inglés en escenas poco comunes; si encuentras una, repórtala con captura.

## Cómo se hizo (uso de IA)

Este proyecto usa inteligencia artificial y lo decimos claro:

- **Traducción base:** modelo local **Qwen** (qwen3.5 9B) corriendo con Ollama en una PC propia, partiendo de un
  diccionario revisado. Después, una pasada de revisión de gramática de todas las líneas, también con Qwen.
- **Sistema y correcciones:** el código del sistema se desarrolló con ayuda de **Claude** (y antes Codex). Algunas
  frases difíciles (combate, menús, textos dentro del código del juego) se corrigieron a mano con ayuda de Claude.
- **Revisión humana:** pruebas jugando y capturas de errores; cada error encontrado se corrige como patrón en todo el juego.

Si prefieres traducciones 100 % humanas, este proyecto no lo es; cualquier ayuda para pulirlo a mano es bienvenida.

## Cómo funciona

En vez de traducir en pantalla mientras juegas, se traduce **el código del juego antes de jugar**, frase completa con sus
macros. Así el texto tiene sentido, el género concuerda (chico/chica, él/ella) y el juego va igual de rápido que el original.

Controles en cada armado (si alguno falla, no se publica):
- el código del juego queda idéntico al original; solo cambia el texto (`motor_nuevo/revisar_armado.py`);
- sintaxis de las macros igual a la del original;
- el JavaScript del juego y el de los pasajes se revisan con **Node.js** (`motor_nuevo/node_pasajes.py`).

## Armar el juego desde aquí

Requisitos: Python 3, Node.js (para la validación) y el juego original **Degrees of Lewdity 0.5.13.8** en inglés
(del sitio oficial). Copia el HTML original y la carpeta `img` dentro de `Degrees of Lewdity/`:

```
Degrees of Lewdity/Degrees of Lewdity 0.5.13.8.html
Degrees of Lewdity/img/
```

Luego, desde `motor_nuevo/`:

```
python armar_nuevo.py "../Degrees of Lewdity/Degrees of Lewdity 0.5.13.8.html" "../Degrees of Lewdity/Degrees of Lewdity - Espanol.html"
python revisar_armado.py "../Degrees of Lewdity/Degrees of Lewdity 0.5.13.8.html" "../Degrees of Lewdity/Degrees of Lewdity - Espanol.html"
```

El armado imprime al final la revisión con Node (`OK`, `ROTOS: 0`, `no compilan: 0`).

## Cómo ayudar

- **Reportar errores:** abre un *Issue* con una captura, el texto y dónde estabas en el juego.
- **Corregir una frase:**
  - línea completa del juego → `motor_nuevo/lineas_manual.json` (`"línea en inglés": "línea en español"`);
  - texto dentro de una macro o de un pasaje concreto → `motor_nuevo/pasaje_literales.json` (por nombre de pasaje);
  - textos de botones/etiquetas → `motor_nuevo/etiquetas_es.json`; textos que se ven en pantalla sueltos → `motor_nuevo/pantalla_manual.json`.
  Conserva las macros `<<...>>`, variables `$x`/`_x` y etiquetas HTML tal cual. Arma y corre la revisión antes de enviar el *Pull Request*.

Vocabulario: español latinoamericano (ustedes, nunca vosotros; coger, verga, venirse, calzones, auto, cajuela);
nombres de calles en inglés; "strap-on" sin traducir. Género del jugador con `<<po>>` (o/a), `<<pun>>` (un/una), `<<pel>>` (el/la).

## Licencia

El sistema y la traducción de este repositorio: licencia MIT (ver `LICENSE`).
Degrees of Lewdity es obra de Vrelnir; este repositorio no incluye el juego original.
