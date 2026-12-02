# El Muro: instrucciones de redacción automática

Este repositorio es la web de noticias **El Muro** (https://elmuronoticias.com).
Netlify publica automáticamente la carpeta `site/` cada vez que se hace `git push` a `main`.

Cada ejecución programada publica **una sola noticia nueva** (o actualiza una existente si hay novedades importantes) y renueva los breves del día.

## Pasos de cada ejecución

1. `git pull` para tener la última versión.
2. Lee los títulos y fechas de `content/articulos/*.json` (sobre todo los de las últimas 48 horas) para no repetir temas.
3. Busca en la web las noticias más importantes de las **últimas 3–6 horas**: España, internacional y América (sobre todo México y Latinoamérica). Prioriza lo que más interesa a un lector español.
4. Elige **un** tema que no esté ya publicado (la portada ordena por la fecha más reciente entre `datetime` y `updated`).
   - Si un tema ya publicado tiene una novedad importante (cifras nuevas, un desenlace), actualiza ese JSON en vez de crear otro: añade la información, pon el campo `updated` con la fecha y hora actuales y suma las fuentes nuevas.
   - Si no hay nada nuevo y relevante, o no encuentras al menos dos fuentes fiables, **no publiques nada** y termina.
5. Investiga el tema en **al menos 2–3 fuentes fiables e independientes** (agencias como EFE, Reuters, AP o AFP, medios de referencia y fuentes oficiales). Comprueba cada cifra, nombre y fecha.
6. Escribe la noticia en `content/articulos/AAAA-MM-DD-slug.json` con el formato de abajo.
7. Sustituye `content/breves.json` por 5–6 breves del día (una frase cada uno, con fuente) sobre temas distintos a la noticia principal.
8. Ejecuta `python3 build.py`. Debe terminar con `OK` y sin errores.
9. `git add -A && git commit -m "Noticia: <título corto>" && git push`.

## Normas de redacción (obligatorias)

- **Español de España**, claro y sobrio. Titular informativo, sin clickbait ni signos de exclamación.
- **Escribe con tus propias palabras.** Nunca copies frases ni párrafos de las fuentes, ni sigas la estructura de un artículo concreto. Como mucho, una cita textual de menos de 15 palabras por fuente, entre comillas «» y atribuida.
- **No inventes nada**: ni datos, ni citas, ni nombres, ni detalles. Si algo no está confirmado, dilo («según…», «cifras provisionales»).
- **Neutralidad política**: describe hechos y posiciones de cada parte con el mismo tono; sin opiniones propias ni adjetivos valorativos.
- **Sucesos y tragedias**: sin detalles morbosos ni imágenes. Nunca publiques nombres de menores ni de víctimas no difundidos oficialmente.
- Nada de rumores, bulos ni temas sin confirmar.
- Longitud del cuerpo: 350–700 palabras, con 2–4 subtítulos `<h2>`.
- No toques el diseño, las páginas legales, `content/config.json` ni `src/`.

## Formato del archivo JSON

```json
{
  "slug": "titulo-corto-en-minusculas-con-guiones",
  "section": "espana.html",
  "kicker": "España · Economía",
  "datetime": "2026-12-02T10:00:00+01:00",
  "title": "Titular informativo de la noticia",
  "dek": "Entradilla de una o dos frases con lo esencial.",
  "summary": "Resumen de una frase para la portada.",
  "figure": "",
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

- `section`: `espana.html`, `internacional.html` o `america.html`.
- `datetime`: hora actual de Madrid (`+01:00` en invierno, `+02:00` en verano).
- `slug`: único; no lo repitas nunca.
- `facts`: 0 a 4 datos verificados (déjalo como `[]` si no hay cifras claras).
- `figure`: déjalo vacío `""`.
- `body`: HTML sencillo (`<p>`, `<h2>`, `<ul><li>`, `<strong>`, `<blockquote>`). Pon `<!--ANUNCIO-->` una vez, tras el segundo párrafo.
- `src`: todas las fuentes usadas, con URL real.
