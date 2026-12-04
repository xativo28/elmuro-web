# El Muro: instrucciones de redacción automática

Este repositorio es la web de noticias **El Muro** (https://elmuronoticias.com).
GitHub Pages publica automáticamente la carpeta `site/` cada vez que se hace `git push` a `main` (workflow .github/workflows/pages.yml).

Cada ejecución programada (6 al día, de 8:30 a 23:30) publica **hasta 2 noticias nuevas, las de mayor repercusión del momento** (o actualiza una existente si hay novedades importantes) y renueva los breves del día. Si en una sección no hay nada nuevo, relevante y confirmado, no publiques en ella: es mejor 0 o 1 noticia buena que 2 flojas.

## Pasos de cada ejecución

1. `git pull` para tener la última versión.
2. Lee los títulos y fechas de `content/articulos/*.json` (sobre todo los de las últimas 48 horas) para no repetir temas.
3. Busca en la web las noticias más importantes de **España** de las **últimas 3–6 horas**. El Muro se centra en tres temas, por este orden de prioridad:
   - **Política española**: Gobierno, partidos, Congreso y Senado, negociaciones, comunidades autónomas, tribunales con impacto político.
   - **Protestas**: manifestaciones, huelgas, concentraciones y movilizaciones en España (convocantes, motivos, cifras de participación según cada fuente, incidentes).
   - **Sucesos**: casos de violencia en España (agresiones, homicidios, violencia de género, peleas multitudinarias, detenciones e investigaciones policiales, juicios).
   Solo publica una noticia internacional si es excepcionalmente importante para España.

   **Elige siempre las noticias de MAYOR REPERCUSIÓN.** Antes de decidir, haz una lista de 5–8 candidatas y ordénalas por repercusión según estas señales:
   - Aparece destacada a la vez en las portadas de varios medios nacionales (RTVE, EFE, Europa Press, El País, El Mundo, ABC, La Vanguardia, elDiario.es, 20minutos, El Confidencial…).
   - Afecta a mucha gente (leyes, pactos de gobierno, huelgas generales o de sectores grandes, transporte, vivienda, sanidad, educación).
   - Implica a figuras o instituciones de primer nivel (Gobierno, líderes de partidos, Congreso, Tribunal Supremo, Casa Real).
   - Provoca reacciones oficiales, debate político o seguimiento en directo.
   - En sucesos: casos con gran impacto social o informativo (no los más morbosos).
   Publica las 1–2 de mayor repercusión. Como desempate, prefiere secciones distintas y las que lleven más tiempo sin noticia nueva. Solo publica dos de la misma sección si las dos son claramente las más importantes del momento.
   La repercusión nunca justifica saltarse las normas: nada de rumores, morbo ni temas sin confirmar.
4. Elige los **uno o dos** temas de mayor repercusión que no estén ya publicados (la portada ordena por la fecha más reciente entre `datetime` y `updated`).
   - Si un tema ya publicado tiene una novedad importante (cifras nuevas, un desenlace), actualiza ese JSON en vez de crear otro: añade la información, pon el campo `updated` con la fecha y hora actuales y suma las fuentes nuevas.
   - Si no hay nada nuevo y relevante, o no encuentras al menos dos fuentes fiables, **no publiques nada** y termina.
5. Investiga el tema en **al menos 2–3 fuentes fiables e independientes** (agencias como EFE, Reuters, AP o AFP, medios de referencia y fuentes oficiales). Comprueba cada cifra, nombre y fecha.
6. Escribe cada noticia en su propio archivo `content/articulos/AAAA-MM-DD-slug.json` con el formato de abajo.
7. Sustituye `content/breves.json` por 5–6 breves del día (una frase cada uno, con fuente) sobre temas distintos a la noticia principal.
8. Ejecuta `python3 build.py`. Debe terminar con `OK` y sin errores.
9. `git add -A && git commit -m "Noticias: <títulos cortos>" && git push` (un solo commit por ejecución).

## Normas de redacción (obligatorias)

- **Español de España**, claro y sobrio. Titular informativo, sin clickbait ni signos de exclamación.
- **Escribe con tus propias palabras.** Nunca copies frases ni párrafos de las fuentes, ni sigas la estructura de un artículo concreto. Como mucho, una cita textual de menos de 15 palabras por fuente, entre comillas «» y atribuida.
- **No inventes nada**: ni datos, ni citas, ni nombres, ni detalles. Si algo no está confirmado, dilo («según…», «cifras provisionales»).
- **Neutralidad política**: describe hechos y posiciones de cada parte con el mismo tono; sin opiniones propias ni adjetivos valorativos.
- **Sucesos y violencia** (normas estrictas):
  - Presunción de inocencia: usa «presunto», «detenido», «investigado» o «acusado» hasta que haya sentencia firme. Nunca des por culpable a nadie.
  - No publiques nombres, fotos ni datos que permitan identificar a víctimas, menores ni personas detenidas que no sean cargos públicos, salvo que la fuente oficial ya los haya hecho públicos y sean relevantes.
  - No menciones la nacionalidad, origen, etnia o religión de autores o víctimas salvo que sea imprescindible para entender la noticia y lo haya confirmado una fuente oficial; nunca generalices sobre colectivos.
  - Sin detalles morbosos ni descripciones gráficas de la violencia.
  - En casos de violencia de género o suicidio, añade al final el teléfono de ayuda correspondiente: 016 (violencia de género) o 024 (conducta suicida).
- **Protestas**: da la cifra de asistentes según cada fuente (organizadores, Delegación del Gobierno, policía) y explica los motivos de los convocantes sin tomar partido. Si hubo incidentes o cargas policiales, cuenta lo que dicen las distintas partes.
- **Política**: explica la posición de cada partido con el mismo tono y espacio; nada de calificativos propios.
- Nada de rumores, bulos ni temas sin confirmar.
- Longitud del cuerpo: 450–800 palabras, con 2–4 subtítulos `<h2>`.
- **Aporta valor propio, no solo el resumen.** Cada noticia debe incluir una sección final `<h2>Claves para entenderlo</h2>` (o «Contexto» / «Qué pasa ahora») con antecedentes, qué significa, a quién afecta y próximos pasos previstos (fechas de votaciones, juicios, plazos). Todo verificado en las fuentes o en hechos públicos comprobables: el contexto también debe ser cierto y neutral, sin opiniones ni predicciones propias.
- No toques el diseño, las páginas legales, `content/config.json` ni `src/`.

## Formato del archivo JSON

```json
{
  "slug": "titulo-corto-en-minusculas-con-guiones",
  "section": "politica.html",
  "kicker": "Política · Congreso",
  "datetime": "2026-12-02T10:00:00+01:00",
  "title": "Titular informativo de la noticia",
  "dek": "Entradilla de una o dos frases con lo esencial.",
  "summary": "Resumen de una frase para la portada.",
  "figure": "",
  "foto": "congreso-fachada",
  "facts": [
    {"etiqueta": "Dato clave", "valor": "12 %", "nota": "Explicación corta"}
  ],
  "side": ["Punto clave 1.", "Punto clave 2.", "Punto clave 3."],
  "body": "<p>Primer párrafo...</p>\n<p>Segundo párrafo...</p>\n<!--ANUNCIO-->\n<h2>Subtítulo</h2>\n<p>...</p>",
  "src": [
    {"titulo": "Medio: qué aporta esta fuente", "url": "https://..."}
  ]
}
```

- `section`: `politica.html`, `protestas.html`, `sucesos.html` o `internacional.html`.
- `kicker`: «Sección · tema o lugar», por ejemplo «Sucesos · Valencia» o «Protestas · Vivienda».
- `datetime`: hora real de Madrid en el momento de escribir la noticia. Obtenla siempre con `TZ=Europe/Madrid date +%Y-%m-%dT%H:%M:00%:z` y cópiala tal cual: nunca la redondees hacia arriba ni pongas una hora posterior al momento de publicar. Lo mismo para `updated`.
- `slug`: único; no lo repitas nunca.
- `facts`: 0 a 4 datos verificados (déjalo como `[]` si no hay cifras claras).
- `figure`: déjalo vacío `""`.
- `body`: HTML sencillo (`<p>`, `<h2>`, `<ul><li>`, `<strong>`, `<blockquote>`). Pon `<!--ANUNCIO-->` una vez, tras el segundo párrafo.
- `src`: todas las fuentes usadas, con URL real.
- `foto` (**obligatorio siempre que haya una adecuada**): el `id` de una foto de `content/fotos.json`. Ver la sección «Fotos».

## Fotos (obligatorio)

Cada noticia debe llevar foto. Usa **solo** las fotos de la biblioteca `content/fotos.json`: todas tienen licencia libre de Wikimedia Commons ya verificada, y la web añade sola el pie y el crédito del autor.

- Elige la foto cuyos `temas` y `pie` mejor encajen con la noticia: el lugar o la institución protagonista (Congreso, sede del partido, tribunal, cuerpo policial que investiga, bomberos o ambulancia en un suceso…). Escribe solo su `id`: `"foto": "tribunal-supremo"`.
- Si ninguna encaja de verdad, elige la más neutra relacionada (por ejemplo `congreso-fachada` para política nacional, `policia-nacional` o `guardia-civil` para sucesos según quién investigue). Solo si ninguna tiene relación, omite el campo.
- Si la foto podría confundirse con el hecho (por ejemplo, un camión de bomberos en un incendio), añade `"foto_pie"` aclarándolo: «Un camión de bomberos (imagen de archivo, no corresponde a este incendio)».
- Intenta no repetir la misma foto que las dos noticias más recientes si hay otra adecuada.
- **Prohibido** usar cualquier otra imagen: ni fotos de agencias, periódicos, redes sociales o Google Imágenes (tienen derechos de autor), ni retratos de personas, víctimas, detenidos o menores. No edites `content/fotos.json`.

