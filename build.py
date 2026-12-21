"""Genera la web estática de El Diario Muro en ./site"""
import json, math, os, shutil, html
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")
DOMAIN = "https://elmuronoticias.com"   # cámbialo por tu dominio
SITE = "El Muro"

NAV = [("index.html", "Portada"), ("politica.html", "Política"), ("protestas.html", "Protestas"),
       ("sucesos.html", "Sucesos"), ("internacional.html", "Internacional"), ("quienes-somos.html", "Quiénes somos")]

def ad(kind, fmt="auto", label="Anuncio adaptable", layout=None):
    lay = f' data-layout="{layout}"' if layout else ""
    return f'<div class="ad {kind}" data-slot="0000000000" data-format="{fmt}"{lay}><span class="ph">{label}</span></div>'

def page(path, title, desc, body, active=None, extra_head="", og_type="website", image=None, robots="index, follow, max-image-preview:large, max-snippet:-1"):
    depth = path.count("/")
    url = f"{DOMAIN}/" if path == "index.html" else f"{DOMAIN}/{path}"
    image = image or f"{DOMAIN}/assets/og.png"
    img_alt = html.escape(title) if image != f"{DOMAIN}/assets/og.png" else f"{SITE}: noticias de España"
    pre = "../" * depth
    nav = "".join(
        f'<a href="{pre}{h}"{" aria-current=page" if h == active else ""}>{t}</a>' for h, t in NAV)
    doc = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-adsense-account" content="{CONFIG['adsense_client']}">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="robots" content="{robots}">
<meta name="google-site-verification" content="Cyp0u_bc-lQ61yOLEy-lLOc9NMMtWUxf7Spr8tyP03s">
<link rel="canonical" href="{url}">
<link rel="alternate" type="application/rss+xml" title="{SITE}" href="{DOMAIN}/feed.xml">
<link rel="icon" href="{pre}favicon.ico" sizes="any">
<link rel="icon" type="image/png" href="{pre}assets/icon.png">
<link rel="apple-touch-icon" href="{pre}assets/apple-touch-icon.png">
<meta name="theme-color" content="#c8001a">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta property="og:image:alt" content="{img_alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{image}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap" onload="this.onload=null;this.rel='stylesheet'">
<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600;800&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap"></noscript>
<link rel="stylesheet" href="{pre}assets/style.css">
{extra_head}</head>
<body>
<a class="skip" href="#main">Saltar al contenido</a>
<header class="top">
  <div class="wrap date" id="today">Martes, 1 de diciembre de 2026</div>
  <div class="wrap mast">
    <a class="logo" href="{pre}index.html">El <b>Muro</b></a>
    <nav aria-label="Secciones">{nav}</nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer>
  <div class="wrap">
    <div class="links">
      <a href="{pre}quienes-somos.html">Quiénes somos</a><a href="{pre}contacto.html">Contacto</a>
      <a href="https://x.com/ELMURONOTICIA" rel="noopener me">Síguenos en X</a><a href="{pre}aviso-legal.html">Aviso legal</a><a href="{pre}privacidad.html">Privacidad y cookies</a>
    </div>
    © 2026 {SITE}. Los anuncios aparecen señalados como «Publicidad».
  </div>
</footer>
<script data-goatcounter="https://elmuronoticias.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
<script src="{pre}assets/site.js"></script>
</body>
</html>
"""
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(doc)

# ---------- Hemiciclo con datos reales ----------
PARTIES = [  # orden de izquierda a derecha en el hemiciclo
    ("EH Bildu", 7, "#9fbf1a"), ("ERC", 11, "#f5a623"), ("BNG", 3, "#76b4dd"),
    ("Frente Amplio", 10, "#8e44ad"), ("Adelante Andalucía", 4, "#0f766e"), ("Compromís", 3, "#e46c2c"),
    ("PSOE", 116, "#e1061a"), ("PNV", 3, "#2e7d32"), ("Junts", 5, "#20c0b2"),
    ("CC", 2, "#e0b800"), ("PP", 132, "#1d84ce"), ("UPN", 2, "#1f3f8a"), ("Vox", 52, "#5ab030"),
]
assert sum(p[1] for p in PARTIES) == 350

def hemicycle():
    W, H, cx, cy = 600, 320, 300, 300
    rows, rmin, rmax = 12, 110, 285
    radii = [rmin + (rmax - rmin) * i / (rows - 1) for i in range(rows)]
    total_len = sum(radii)
    counts = [round(350 * r / total_len) for r in radii]
    counts[-1] += 350 - sum(counts)
    seats = []
    for r, n in zip(radii, counts):
        for k in range(n):
            a = math.pi - math.pi * k / (n - 1)
            seats.append((a, cx + r * math.cos(a), cy - r * math.sin(a)))
    seats.sort(key=lambda s: -s[0])
    colors = []
    for name, n, c in PARTIES:
        colors += [c] * n
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.6" fill="{c}"/>' for (_, x, y), c in zip(seats, colors))
    legend = "".join(f'<li><i style="background:{c}"></i>{n} {s}</li>' for n, s, c in sorted(PARTIES, key=lambda p: -p[1]))
    return (f'<figure class="fig" style="margin:20px 0 0"><svg viewBox="0 0 {W} {H}" role="img" '
            f'aria-label="Reparto de los 350 escaños del Congreso: PP 132, PSOE 116, Vox 52, ERC 11, Frente Amplio 10, EH Bildu 7, Junts 5, Adelante Andalucía 4, Compromís 3, BNG 3, PNV 3, CC 2, UPN 2">'
            f'{dots}<text x="300" y="262" text-anchor="middle" font-family="Archivo,sans-serif" font-size="40" font-weight="800" fill="var(--ink)">350</text>'
            f'<text x="300" y="290" text-anchor="middle" font-family="Archivo,sans-serif" font-size="14" fill="var(--mute)">escaños · mayoría absoluta: 176</text></svg>'
            f'<ul class="legend">{legend}</ul>'
            f'<figcaption class="figcap">Resultados provisionales del Ministerio del Interior. Partidos ordenados aproximadamente de izquierda a derecha.</figcaption></figure>')

def sources(items):
    li = "".join(f'<li><a href="{s["url"]}" rel="noopener">{s["titulo"]}</a></li>' for s in items)
    return f'<div class="src"><h2>Fuentes</h2><ul>{li}</ul><p class="note">Información actualizada el {UPDATED_TXT}. Los datos pueden cambiar.</p></div>'

SECTION_NAMES = {"politica.html": "Política", "protestas.html": "Protestas", "sucesos.html": "Sucesos", "internacional.html": "Internacional"}
PUBLISHER = {"@type": "NewsMediaOrganization", "name": SITE, "url": f"{DOMAIN}/",
             "logo": {"@type": "ImageObject", "url": f"{DOMAIN}/assets/logo.png", "width": 600, "height": 60},
             "sameAs": ["https://x.com/ELMURONOTICIA"], "publishingPrinciples": f"{DOMAIN}/quienes-somos.html",
             "inLanguage": "es-ES", "foundingDate": "2026-12-01"}

# ---------- Imagen propia de cada noticia (titular sobre fondo de la marca) ----------
def card_url(a):
    if foto_ok(a):
        return a["foto"]["url"]
    return f'{DOMAIN}/assets/cards/{a["slug"]}.png' if a.get("_card") else f"{DOMAIN}/assets/og.png"

def make_card(a):
    try:
        from PIL import Image, ImageDraw, ImageFont
        B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
        W, H, M = 1200, 675, 72
        INK, RED, MUTE = (20, 20, 20), (200, 0, 26), (91, 91, 88)
        im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
        d.rectangle([0, 0, W, 14], fill=RED)
        k = ImageFont.truetype(B, 30)
        d.text((M, 62), a["kicker"].upper(), font=k, fill=RED)
        for size in (64, 58, 52, 46, 40):
            f = ImageFont.truetype(B, size); lines, cur = [], ""
            for w in a["title"].split():
                t = (cur + " " + w).strip()
                if d.textlength(t, font=f) <= W - 2 * M: cur = t
                else: lines.append(cur); cur = w
            lines.append(cur)
            if len(lines) * size * 1.18 <= 400: break
        y = 125
        for ln in lines:
            d.text((M, y), ln, font=f, fill=INK); y += int(size * 1.18)
        d.rectangle([M, H - 108, W - M, H - 104], fill=INK)
        lf = ImageFont.truetype(B, 44)
        d.text((M, H - 86), "El ", font=lf, fill=INK)
        d.text((M + d.textlength("El ", font=lf), H - 86), "Muro", font=lf, fill=RED)
        df = ImageFont.truetype(R, 26); ds = date_es(a["datetime"])
        d.text((W - M - d.textlength(ds, font=df), H - 76), ds, font=df, fill=MUTE)
        os.makedirs(os.path.join(OUT, "assets", "cards"), exist_ok=True)
        im.save(os.path.join(OUT, "assets", "cards", a["slug"] + ".png"), optimize=True)
        a["_card"] = True
    except Exception as e:
        print("Aviso: sin imagen para", a["slug"], e)

def jsonld(a):
    url = f'{DOMAIN}/noticias/{a["slug"]}.html'
    sec = SECTION_NAMES.get(a["section"], "")
    art = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": a["title"][:110],
        "description": a["dek"], "datePublished": a["datetime"], "dateModified": a.get("updated", a["datetime"]),
        "image": list(dict.fromkeys(([a["foto"]["url"]] if foto_ok(a) else []) + ([f'{DOMAIN}/assets/cards/{a["slug"]}.png'] if a.get("_card") else [f"{DOMAIN}/assets/og.png"]))), "articleSection": sec, "inLanguage": "es-ES",
        "isAccessibleForFree": True, "url": url, "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "author": {"@type": "Organization", "name": f"Redacción {SITE}", "url": f"{DOMAIN}/quienes-somos.html"},
        "publisher": PUBLISHER}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Portada", "item": f"{DOMAIN}/"},
        {"@type": "ListItem", "position": 2, "name": sec, "item": f'{DOMAIN}/{a["section"]}'},
        {"@type": "ListItem", "position": 3, "name": a["title"]}]}
    meta = (f'<meta property="article:published_time" content="{a["datetime"]}">\n'
            f'<meta property="article:modified_time" content="{a.get("updated", a["datetime"])}">\n'
            f'<meta property="article:section" content="{sec}">\n')
    return meta + "".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + "</script>\n" for x in (art, crumbs))


# ---------- Contenido: un archivo JSON por noticia en content/articulos ----------
CONTENT = os.path.join(ROOT, "content")
CONFIG = json.load(open(os.path.join(CONTENT, "config.json"), encoding="utf-8"))
A = []
for fn in os.listdir(os.path.join(CONTENT, "articulos")):
    if fn.endswith(".json"):
        A.append(json.load(open(os.path.join(CONTENT, "articulos", fn), encoding="utf-8")))
A.sort(key=lambda a: max(a["datetime"], a.get("updated", "")), reverse=True)
BRIEFS = json.load(open(os.path.join(CONTENT, "breves.json"), encoding="utf-8"))
# Fotos: "foto" puede ser el id de una foto de content/fotos.json (lo normal) o un objeto completo.
FOTOS = {f["id"]: f for f in json.load(open(os.path.join(CONTENT, "fotos.json"), encoding="utf-8"))}
for _a in A:
    _f = _a.get("foto")
    if isinstance(_f, str):
        if _f in FOTOS:
            _a["foto"] = dict(FOTOS[_f])
        else:
            print("Aviso: foto desconocida", _f, "en", _a["slug"]); _a.pop("foto")
    if isinstance(_a.get("foto"), dict):
        _a["foto"] = dict(_a["foto"])
        _a["foto"]["pie"] = _a.get("foto_pie") or (_a["foto"].get("pie", "").rstrip(".") + " (imagen de archivo)").strip()
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]

def date_es(d, hora=False):
    y, m, dd = d[:10].split("-")
    s = f"{int(dd)} de {MESES[int(m) - 1]} de {y}"
    if hora and len(d) >= 16:
        s += f", {d[11:16]}"
    return s

UPDATED = max(a.get("updated", a["datetime"]) for a in A)[:10]
UPDATED_TXT = date_es(UPDATED)

LICENSES = {"CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/deed.es",
            "CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0/deed.es",
            "CC BY-SA 2.5": "https://creativecommons.org/licenses/by-sa/2.5/deed.es",
            "CC BY-SA 2.0": "https://creativecommons.org/licenses/by-sa/2.0/deed.es",
            "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/deed.es",
            "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0/deed.es",
            "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/deed.es",
            "CC BY-SA 3.0 es": "https://creativecommons.org/licenses/by-sa/3.0/es/deed.es",
            "CC0": "https://creativecommons.org/publicdomain/zero/1.0/deed.es"}

def esc(t):
    return html.escape(str(t or ""), quote=True)

def foto_ok(a):
    f = a.get("foto") or {}
    return bool(f.get("url", "").startswith("https://upload.wikimedia.org/") and f.get("autor") and f.get("licencia") and f.get("pagina"))

def foto_credit(f):
    lic = esc(f["licencia"]); href = LICENSES.get(f["licencia"])
    lic_html = f'<a href="{href}" rel="noopener license">{lic}</a>' if href else lic
    return f'Foto: {esc(f["autor"])} / <a href="{esc(f["pagina"])}" rel="noopener">Wikimedia Commons</a> ({lic_html})'

def foto_img(a, cls="", eager=False):
    f = a["foto"]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img class="{cls}" src="{esc(f["url"])}" alt="{esc(f.get("alt", ""))}" width="1280" height="720" {load} decoding="async" referrerpolicy="no-referrer">'

def foto_figure(a, eager=True):
    f = a["foto"]
    pie = esc(f.get("pie", ""))
    return (f'<figure class="photo">{foto_img(a, eager=eager)}'
            f'<figcaption>{pie + " · " if pie else ""}{foto_credit(f)}</figcaption></figure>')

def figure(a):
    if foto_ok(a) and not a.get("figure"):
        return foto_figure(a)
    if a.get("figure") == "hemiciclo":
        return hemicycle()
    if a.get("figure") == "sismograma":
        return '<div class="fig seis"><svg id="seis" aria-hidden="true"></svg></div><p class="figcap">Ilustración de un sismograma; no es el registro real de la estación.</p>'
    return ""

if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(os.path.join(OUT, "assets"))
shutil.copy(os.path.join(ROOT, "src", "style.css"), os.path.join(OUT, "assets", "style.css"))
js = open(os.path.join(ROOT, "src", "site.js"), encoding="utf-8").read()
js = js.replace("var ADSENSE_CLIENT = 'ca-pub-XXXXXXXXXXXXXXXX';", f"var ADSENSE_CLIENT = '{CONFIG['adsense_client']}';")
open(os.path.join(OUT, "assets", "site.js"), "w", encoding="utf-8").write(js)
shutil.copy(os.path.join(ROOT, "src", "LEEME.txt"), os.path.join(OUT, "LEEME.txt"))
for img in ("og.png", "logo.png", "icon.png", "apple-touch-icon.png"):
    shutil.copy(os.path.join(ROOT, "src", img), os.path.join(OUT, "assets", img))
shutil.copy(os.path.join(ROOT, "src", "favicon.ico"), os.path.join(OUT, "favicon.ico"))

INART = ad("inart", "fluid", "Anuncio dentro del artículo", "in-article")
for a in A:
    make_card(a)
    facts = "".join(f'<div><dt>{f["etiqueta"]}</dt><dd>{f["valor"]}<small>{f["nota"]}</small></dd></div>' for f in a.get("facts", []))
    facts = f'<dl class="facts">{facts}</dl>' if facts else ""
    side = "".join(f"<li>{s}</li>" for s in a.get("side", []))
    others = "".join(f'<li><a href="{o["slug"]}.html">{o["title"]}</a></li>' for o in A[:8] if o is not a)
    secname = SECTION_NAMES.get(a["section"], "")
    same = [o for o in A if o["section"] == a["section"] and o is not a][:5]
    related = (f'<section class="related"><h2>Más de {secname}</h2><ul>' + "".join(f'<li><a href="{o["slug"]}.html">{o["title"]}</a></li>' for o in same) +
               f'</ul><p><a href="../{a["section"]}">Todas las noticias de {secname}</a></p></section>') if same else ""
    body_html = a["body"].replace("<!--ANUNCIO-->", INART, 1).replace("<!--ANUNCIO-->", "")
    if INART not in body_html:
        parts = body_html.split("</p>", 2)
        body_html = "</p>".join(parts[:2]) + "</p>" + INART + parts[2] if len(parts) == 3 else body_html + INART
    upd = a.get("updated", a["datetime"])
    body = f"""
<div class="wrap">{ad("wide", "horizontal", "Anuncio 728×90 / adaptable")}</div>
<section class="wrap art-head">
  <p class="kicker">{a["kicker"]}</p>
  <h1>{a["title"]}</h1>
  <p class="dek">{a["dek"]}</p>
  <p class="meta">Redacción {SITE} · Publicado el <time datetime="{a["datetime"]}">{date_es(a["datetime"], True)}</time>{' · Actualizado el <time datetime="' + upd + '">' + date_es(upd, True) + '</time>' if upd != a["datetime"] else ""}</p>
  {figure(a)}
  {facts}
</section>
<div class="wrap grid">
  <article>{body_html}{ad("inart", "auto")}{sources(a["src"])}{related}</article>
  <aside class="side">
    <div><h2>Lo esencial</h2><ul>{side}</ul></div>
    {ad("tall", "vertical", "Anuncio 300×600")}
    <div><h2>Más noticias</h2><ul>{others}</ul></div>
  </aside>
</div>"""
    page(f'noticias/{a["slug"]}.html', f'{a["title"]} | {SITE}', a["dek"], body, a["section"], jsonld(a), og_type="article", image=card_url(a))

# ---------- Portada ----------
lead, rest = A[0], A[1:7]
older = A[7:30]
card = lambda a: (f'<div class="card">' + (f'<a class="thumb" href="noticias/{a["slug"]}.html" tabindex="-1" aria-hidden="true">{foto_img(a)}</a>' if foto_ok(a) else "") +
    f'<p class="kicker">{a["kicker"]}</p><h3><a href="noticias/{a["slug"]}.html">{a["title"]}</a></h3><p>{a["summary"]}</p><p class="meta">{date_es(a["datetime"], True)}</p></div>')
cards = "".join(card(a) for a in rest)
lead_fig = figure(lead) if (lead.get("figure") or foto_ok(lead)) else ""
lead_side = f'<a href="noticias/{lead["slug"]}.html" aria-label="Leer la noticia" style="text-decoration:none">{lead_fig}</a>' if lead_fig else \
    '<div class="side"><h2>Lo esencial</h2><ul style="font-size:17px">' + "".join(f'<li>{s}</li>' for s in lead.get("side", [])) + '</ul></div>'
briefs = "".join(f'<li><b>{b["pais"]}</b>{b["texto"]} <a class="meta" href="{b["url"]}" rel="noopener">Fuente</a></li>' for b in BRIEFS)
more = "".join(f'<li><b>{a["kicker"]}</b><a href="noticias/{a["slug"]}.html">{a["title"]}</a></li>' for a in older)
more_html = f'<section class="briefs" style="margin-top:32px"><h2>Más noticias</h2><ul>{more}</ul></section>' if more else ""
home = f"""
<h1 class="sr">{SITE}: noticias de España sobre política, protestas y sucesos</h1>
<div class="wrap">{ad("wide", "horizontal", "Anuncio 728×90 / adaptable")}</div>
<div class="wrap">
  <section class="lead">
    <div>
      <p class="kicker">{lead["kicker"]}</p>
      <h2><a href="noticias/{lead["slug"]}.html">{lead["title"]}</a></h2>
      <p>{lead["dek"]}</p>
      <p class="meta">{date_es(lead["datetime"], True)}</p>
    </div>
    <div>{lead_side}</div>
  </section>
  <section class="cards" aria-label="Otras noticias">{cards}</section>
  <div class="home">
    <div><section class="briefs"><h2>Breves del día</h2><ul>{briefs}</ul></section>{more_html}</div>
    <aside class="side">{ad("tall", "vertical", "Anuncio 300×600")}</aside>
  </div>
</div>"""
HOME_LD = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "WebSite", "name": SITE, "alternateName": "El Muro Noticias", "url": f"{DOMAIN}/", "inLanguage": "es-ES", "publisher": {"@id": f"{DOMAIN}/#org"}},
    PUBLISHER | {"@id": f"{DOMAIN}/#org", "description":"Medio digital sobre la actualidad de España: política, protestas y sucesos."}]},
    ensure_ascii=False) + "</script>\n"
page("index.html", f"{SITE} | Noticias de España: política, protestas y sucesos",
     "Noticias de España: política, protestas y sucesos, explicadas con claridad y con sus fuentes.", home, "index.html", HOME_LD)

# ---------- Secciones ----------
SECTIONS = {"politica.html": ("Política", "Gobierno, partidos, Parlamento y tribunales en España."),
            "protestas.html": ("Protestas", "Manifestaciones, huelgas y movilizaciones en España."),
            "sucesos.html": ("Sucesos", "Casos de violencia, investigaciones policiales y juicios en España."),
            "internacional.html": ("Internacional", "Las noticias del mundo que más afectan a España.")}
for fn, (name, desc) in SECTIONS.items():
    items = [a for a in A if a["section"] == fn]
    lst = "".join(card(a) for a in items) or '<p>Aún no hay noticias en esta sección.</p>'
    body = f"""<div class="wrap"><section class="page" style="max-width:none"><h1>{name}</h1><p class="dek">{desc}</p>
<div class="cards" style="border-top:1px solid var(--line)">{lst}</div>{ad("wide", "horizontal", "Anuncio 728×90 / adaptable")}</section></div>"""
    page(fn, f"{name} | {SITE}", f"Últimas noticias de la sección {name} de {SITE}. {desc}", body, fn)

# ---------- Páginas institucionales ----------
OWNER = {"Tu nombre": "Javier Muro González", "Tu nombre o razón social": "Javier Muro González",
         "Tu NIF": "79057242D", "Tu domicilio": "Calle de la Dama d'Elx, 24", "tu correo de contacto": '<a href="mailto:marki1426g@gmail.com">marki1426g@gmail.com</a>',
         "Tu dirección": None}
F = lambda t: OWNER[t] if OWNER.get(t) else f'<span class="fill">{t}</span>'

page("quienes-somos.html", f"Quiénes somos | {SITE}", f"Quiénes hacen {SITE} y cómo trabajamos.", f"""
<div class="wrap"><section class="page">
<h1>Quiénes somos</h1>
<p class="dek">{SITE} es un medio digital independiente centrado en la actualidad de España: política, protestas y sucesos, contados de forma clara y con sus fuentes.</p>
<h2>Cómo trabajamos</h2>
<ul>
<li>Redactamos nuestras propias noticias a partir de fuentes oficiales y de agencias y medios de referencia, y enlazamos siempre esas fuentes al final de cada artículo.</li>
<li>Indicamos la fecha de publicación y la de la última actualización. Cuando una cifra es provisional, lo decimos.</li>
<li>Si cometemos un error, lo corregimos y lo señalamos en el propio artículo.</li>
<li>Separamos la información de la publicidad: los anuncios aparecen siempre marcados como «Publicidad» y no influyen en lo que publicamos.</li>
</ul>
<h2>Equipo</h2>
<p>Director y editor: {F("Tu nombre")}.</p>
<h2>Contacto</h2>
<p>Para correcciones, sugerencias o publicidad, escríbenos desde la página de <a href="contacto.html">contacto</a>.</p>
</section></div>""", "quienes-somos.html")

page("contacto.html", f"Contacto | {SITE}", f"Escribe a la redacción de {SITE}.", f"""
<div class="wrap"><section class="page">
<h1>Contacto</h1>
<p>Escríbenos para enviarnos correcciones, sugerencias o propuestas de colaboración. También puedes escribir a {F("tu correo de contacto")}.</p>
<form id="contacto">
  <label for="c-nombre">Nombre<input id="c-nombre" name="nombre" autocomplete="name" required></label>
  <label for="c-asunto">Asunto<input id="c-asunto" name="asunto" required></label>
  <label for="c-msg">Mensaje<textarea id="c-msg" name="mensaje" required></textarea></label>
  <button type="submit">Escribir el correo</button>
  <p class="note">Al pulsar el botón se abrirá tu programa de correo con el mensaje preparado para enviarlo a marki1426g@gmail.com.</p>
</form>
<script>
document.getElementById("contacto").addEventListener("submit", function (e) {{
  e.preventDefault();
  var f = e.target;
  var body = f.mensaje.value + "\n\n" + f.nombre.value;
  location.href = "mailto:marki1426g@gmail.com?subject=" + encodeURIComponent("[El Muro] " + f.asunto.value) + "&body=" + encodeURIComponent(body);
}});
</script>
</section></div>""", None)

page("gracias.html", f"Mensaje enviado | {SITE}", "Gracias por escribirnos.", robots="noindex, follow", body="""
<div class="wrap"><section class="page"><h1>Gracias por escribirnos</h1><p>Hemos recibido tu mensaje y te responderemos lo antes posible.</p><p><a href="index.html">Volver a la portada</a></p></section></div>""")

page("aviso-legal.html", f"Aviso legal | {SITE}", f"Aviso legal de {SITE}.", f"""
<div class="wrap"><section class="page">
<h1>Aviso legal</h1>
<p>En cumplimiento de la Ley 34/2002, de servicios de la sociedad de la información y de comercio electrónico (LSSI-CE), se informa de los datos del titular de este sitio web:</p>
<ul>
<li>Titular: {F("Tu nombre o razón social")}</li>
<li>NIF/CIF: {F("Tu NIF")}</li>
<li>Domicilio: {F("Tu domicilio")}</li>
<li>Correo electrónico: {F("tu correo de contacto")}</li>
</ul>
<h2>Propiedad intelectual</h2>
<p>Los textos, gráficos y el diseño de {SITE} pertenecen a su titular, salvo que se indique otra cosa. Se permite citar fragmentos breves enlazando al artículo original.</p>
<h2>Enlaces</h2>
<p>{SITE} enlaza a fuentes externas para que los lectores puedan comprobar la información. No nos hacemos responsables del contenido de esos sitios.</p>
<h2>Publicidad</h2>
<p>Este sitio muestra anuncios servidos por Google AdSense. Los anuncios aparecen señalados como «Publicidad».</p>
</section></div>""")

page("privacidad.html", f"Privacidad y cookies | {SITE}", f"Política de privacidad y de cookies de {SITE}.", f"""
<div class="wrap"><section class="page">
<h1>Política de privacidad y cookies</h1>
<h2>Responsable del tratamiento</h2>
<p>{F("Tu nombre o razón social")}, con NIF {F("Tu NIF")} y correo {F("tu correo de contacto")}.</p>
<h2>Qué datos tratamos y para qué</h2>
<p>Si nos escribes por correo electrónico, tratamos tu nombre, tu dirección de correo y tu mensaje únicamente para responderte. La base legal es tu consentimiento. Conservamos los mensajes el tiempo necesario para atenderlos y, como máximo, un año. La web está alojada en GitHub Pages (GitHub, Inc.), que puede registrar datos técnicos de las visitas, como la dirección IP, por motivos de seguridad.</p>
<h2>Publicidad y cookies de terceros</h2>
<p>Este sitio usa Google AdSense para mostrar anuncios. Google y sus socios pueden usar cookies para mostrar anuncios basados en tus visitas anteriores a este y a otros sitios web, siempre que hayas dado tu consentimiento. Puedes consultar cómo usa Google los datos en <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">policies.google.com/technologies/partner-sites</a> y desactivar la publicidad personalizada en <a href="https://adssettings.google.com" rel="noopener">adssettings.google.com</a>.</p>
<p>Al entrar por primera vez te mostramos un aviso de consentimiento en el que puedes aceptar, rechazar o configurar las cookies. Puedes cambiar tu elección en cualquier momento desde ese mismo aviso.</p>
<h2>Tus derechos</h2>
<p>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo a {F("tu correo de contacto")}. Si crees que no hemos tratado bien tus datos, puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es" rel="noopener">aepd.es</a>).</p>
<p class="note">Última actualización: {UPDATED_TXT}.</p>
</section></div>""")

page("404.html", f"Página no encontrada | {SITE}", "La página que buscas no existe.", robots="noindex, follow", body="""
<div class="wrap"><section class="page"><h1>No encontramos esta página</h1><p>Puede que el enlace esté mal o que la noticia se haya movido.</p><p><a href="index.html">Volver a la portada</a></p></section></div>""")

# ---------- Archivos técnicos ----------
with open(os.path.join(OUT, "ads.txt"), "w") as f:
    f.write(f"google.com, {CONFIG['adsense_client'].replace('ca-pub', 'pub')}, DIRECT, f08c47fec0942fa0\n")
INDEXNOW_KEY = "8f3c2a9e5d4b47c1a6e0f7b2c9d81e35"
with open(os.path.join(OUT, f"{INDEXNOW_KEY}.txt"), "w") as f:
    f.write(INDEXNOW_KEY)
with open(os.path.join(OUT, "CNAME"), "w") as f:
    f.write("elmuronoticias.com\n")
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\nSitemap: {DOMAIN}/news-sitemap.xml\n")
x = lambda t: html.escape(t, quote=False)
art_mod = lambda a: a.get("updated", a["datetime"])
pages = [("", UPDATED)] + [(sec, max([art_mod(a) for a in A if a["section"] == sec] or [UPDATED])) for sec in SECTIONS] + \
        [(p, UPDATED) for p in ("quienes-somos.html", "contacto.html", "aviso-legal.html", "privacidad.html")] + \
        [(f'noticias/{a["slug"]}.html', art_mod(a)) for a in A]
with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n')
    IMG = {f'noticias/{a["slug"]}.html': a["foto"]["url"] for a in A if foto_ok(a)}
    for u, mod in pages:
        im = f"<image:image><image:loc>{x(IMG[u])}</image:loc></image:image>" if u in IMG else ""
        f.write(f"  <url><loc>{DOMAIN}/{u}</loc><lastmod>{mod}</lastmod>{im}</url>\n")
    f.write("</urlset>\n")
# Sitemap de Google News: solo noticias de las últimas 48 horas
now = datetime.now(timezone.utc)
recent = [a for a in A if now - datetime.fromisoformat(a["datetime"]) <= timedelta(days=2)]
with open(os.path.join(OUT, "news-sitemap.xml"), "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">\n')
    for a in recent:
        f.write(f'  <url><loc>{DOMAIN}/noticias/{a["slug"]}.html</loc><news:news><news:publication><news:name>{SITE}</news:name>'
                f'<news:language>es</news:language></news:publication><news:publication_date>{a["datetime"]}</news:publication_date>'
                f'<news:title>{x(a["title"])}</news:title></news:news></url>\n')
    f.write("</urlset>\n")
# Feed RSS con las 30 noticias más recientes
rfc = lambda d: datetime.fromisoformat(d).strftime("%a, %d %b %Y %H:%M:%S %z")
with open(os.path.join(OUT, "feed.xml"), "w", encoding="utf-8") as f:
    f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
            f'<title>{SITE}</title><link>{DOMAIN}/</link><description>Noticias de España: política, protestas y sucesos.</description>'
            f'<language>es-es</language><atom:link href="{DOMAIN}/feed.xml" rel="self" type="application/rss+xml"/>\n')
    for a in A[:30]:
        u = f'{DOMAIN}/noticias/{a["slug"]}.html'
        f.write(f'<item><title>{x(a["title"])}</title><link>{u}</link><guid isPermaLink="true">{u}</guid>'
                f'<pubDate>{rfc(a["datetime"])}</pubDate><category>{SECTION_NAMES.get(a["section"], "")}</category>'
                f'<description>{x(a["dek"])}</description></item>\n')
    f.write("</channel></rss>\n")
print("OK", len(os.listdir(OUT)))
