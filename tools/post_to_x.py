"""Publica en X (@ELMURONOTICIA) las noticias nuevas añadidas en el último push.

Lo ejecuta GitHub Actions (.github/workflows/x.yml). Necesita estos secretos del
repositorio (Settings > Secrets and variables > Actions):
  X_API_KEY, X_API_SECRET, X_ACCESS_TOKEN, X_ACCESS_SECRET
Si faltan, no hace nada y termina sin error.
"""
import json, os, subprocess, sys, time

DOMAIN = "https://elmuronoticias.com"
before, after = sys.argv[1], sys.argv[2]
keys = [os.environ.get(k, "") for k in ("X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "X_ACCESS_SECRET")]
if not all(keys):
    print("Faltan las claves de X en los secretos del repositorio: no se publica nada.")
    sys.exit(0)

if set(before) == {"0"}:
    print("Primer push de la rama: no se publica nada.")
    sys.exit(0)
out = subprocess.run(["git", "diff", "--name-only", "--diff-filter=A", before, after, "--", "content/articulos/"],
                     capture_output=True, text=True, check=True).stdout.split()
nuevas = [f for f in out if f.endswith(".json")]
if not nuevas:
    print("No hay noticias nuevas en este push.")
    sys.exit(0)

from requests_oauthlib import OAuth1Session
x = OAuth1Session(*keys)

ICON = {"politica.html": "🏛️", "protestas.html": "📣", "sucesos.html": "🚨", "internacional.html": "🌍"}
for f in nuevas:
    a = json.load(open(f, encoding="utf-8"))
    url = f'{DOMAIN}/noticias/{a["slug"]}.html'
    head = f'{ICON.get(a.get("section"), "🧱")} {a["title"]}'
    # X cuenta cualquier enlace como 23 caracteres; límite 280
    if len(head) > 280 - 25:
        head = head[:280 - 26].rsplit(" ", 1)[0] + "…"
    text = f"{head}\n\n{url}"
    r = x.post("https://api.x.com/2/tweets", json={"text": text})
    print(f, "->", r.status_code, r.text[:300])
    if r.status_code >= 300:
        sys.exit(1)
    time.sleep(5)
