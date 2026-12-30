"""Genera la web en docs/ a partir de content.py.

Uso: python build.py
docs/ es lo que publica GitHub Pages. La version en ingles va en la raiz y la
espanola en docs/es/.
"""
import json
import shutil
from html import escape
from pathlib import Path

from content import CURSEFORGE, GITHUB, KOFI, PROJECTS, SITE, TESTER_GROUPS, TIPS_FORM, UI

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / 'docs'
SIZES = json.loads((ROOT / 'tools' / 'sizes.json').read_text())
REPO = 'https://github.com/Ducktectif/ducktectif.github.io'
# docs/quackprints/ no lleva contador: su aviso de privacidad dice que no hay estadisticas
STATS = 'https://ducktectif.goatcounter.com'
# fotos sin fondo, que se ensenan enteras sobre el color de carpeta
CUTOUTS = {'tamagotchi/render'}

# Huella de pato en pixel art (7x7), el motivo de la web: el detective sigue el rastro.
# huella de pato: tres dedos separados que salen del talon y la membrana, mas clara, entre ellos
FOOT = ('<path d="M10 19.5 3 6M10 19.5V1.8M10 19.5 17 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/>'
        '<path d="M10 19.5 3 6Q6.6 9.6 10 7.2 13.4 9.6 17 6Z" fill="currentColor" opacity=".38"/>'
        '<circle cx="10" cy="19.2" r="1.9" fill="currentColor"/>')
SPRITE = (f'<svg width="0" height="0" style="position:absolute" aria-hidden="true">'
          f'<symbol id="foot" viewBox="0 0 20 22">{FOOT}</symbol></svg>')


def trail(n=3):
    feet = ''.join(f'<svg class="foot" viewBox="0 0 20 22"><use href="#foot"/></svg>' for _ in range(n))
    return f'<span class="trail" aria-hidden="true">{feet}</span>'


def e(s):
    return escape(s, quote=True)


def img_path(key, small=False):
    if key.endswith('.png'):
        return f'img/{key}'
    return f'img/{key}{"-sm" if small else ""}.webp'


def img_tag(key, alt, prefix, small=False, cls='', eager=False):
    path = img_path(key, small)
    w, h = SIZES[path[4:]]
    pixel = ' pixel' if key.startswith('tamagotchi/') and key.endswith('.png') else ''
    if key in CUTOUTS:
        pixel += ' cutout'
    load = 'eager' if eager else 'lazy'
    return (f'<img class="{cls}{pixel}" src="{prefix}{path}" alt="{e(alt)}" width="{w}" height="{h}" '
            f'loading="{load}" decoding="async">')


def body_html(items):
    out = []
    for it in items:
        if isinstance(it, list):
            out.append('<ul>' + ''.join(f'<li>{e(x)}</li>' for x in it) + '</ul>')
        else:
            out.append(f'<p>{e(it)}</p>')
    return '\n'.join(out)


def stamp(p, t, cls=''):
    return f'<span class="stamp stamp--{p["status"]}{cls}">{e(t["status"][p["status"]])}</span>'


def links_html(p, lang, cls='links', extra=()):
    items = list(extra) + p['links']
    if not items:
        return ''
    out = []
    for url, label, primary in items:
        # primary=True: boton principal; 'wanted': el amarillo del pato, solo para apuntarse como tester
        c = 'btn btn--wanted' if primary == 'wanted' else 'btn btn--primary' if primary else 'btn'
        out.append(f'<a class="{c}" href="{e(url)}">{e(label[lang])}</a>')
    return f'<p class="{cls}">' + ''.join(out) + '</p>'


def page(lang, title, description, path, main, prefix, other_href, head=''):
    t = UI[lang]
    canonical = SITE + ('/es/' if lang == 'es' else '/') + path
    alt_en = SITE + '/' + path
    alt_es = SITE + '/es/' + path
    home = f'{prefix}{"es/" if lang == "es" else ""}index.html'
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="en" href="{alt_en}">
<link rel="alternate" hreflang="es" href="{alt_es}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:image" content="{SITE}/img/avatar.png">
<meta name="theme-color" content="#6E1F26">
<link rel="icon" href="{prefix}favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{prefix}apple-touch-icon.png">
<link rel="preload" href="{prefix}fonts/fredoka.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{prefix}style.css">{head}
<script>document.documentElement.classList.add('js');try{{var s=localStorage.getItem('theme');if(s)document.documentElement.dataset.theme=s}}catch(e){{}}</script>
<script src="{prefix}site.js" defer></script>
<script data-goatcounter="{STATS}/count" async src="https://gc.zgo.at/count.js"></script>
</head>
<body>
{SPRITE}
<a class="skip" href="#main">{e(t['skip'])}</a>
<header class="top">
  <a class="wordmark" href="{home}"><img src="{prefix}img/avatar-sm.png" alt="" width="40" height="40">ducktectif</a>
  <nav aria-label="{e(t['nav_cases'])}">
    <a href="{home}#cases">{e(t['nav_cases'])}</a>
    <a href="{home}#how">{e(t['nav_how'])}</a>
    <a href="{other_href}" hreflang="{t['other']}" lang="{t['other']}">{e(t['other_label'])}</a>
    <button class="theme" type="button" aria-label="{e(t['theme'])}" title="{e(t['theme'])}">
      <svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 1a7 7 0 1 0 0 14A7 7 0 0 0 8 1zm0 2v10a5 5 0 0 1 0-10z"/></svg>
    </button>
  </nav>
</header>
<main id="main">
{main}
</main>
<footer class="foot-note">
  <p>{e(t['footer'])} <a href="{REPO}">GitHub</a>. <a href="{KOFI}">Ko-fi</a></p>
  <p>{e(t['stats'])} <a href="https://www.goatcounter.com/help/privacy">GoatCounter</a>.</p>
</footer>
</body>
</html>
'''


def home(lang):
    t = UI[lang]
    prefix = '../' if lang == 'es' else ''
    cases = []
    released = [p for p in PROJECTS if p['status'] != 'dev']
    open_ = [p for p in PROJECTS if p['status'] == 'dev']
    num = {p['slug']: i + 1 for i, p in enumerate(PROJECTS)}

    def href(p):
        return f'projects/{p["slug"]}.html'

    def label(p):
        return f'{t["case"]} {num[p["slug"]]:02d}'

    # caso destacado: el primero, a todo el ancho
    f = released[0]
    tf = f[lang]
    featured = f'''
<article class="case case--featured folder">
  <p class="folder__tab">{label(f)}</p>
  {stamp(f, t, ' stamp--big')}
  <a class="case__media evidence" href="{href(f)}" tabindex="-1" aria-hidden="true">{img_tag(f['image'], '', prefix, small=False, eager=True)}</a>
  <div class="case__text">
    <h3><a href="{href(f)}">{e(f['title'])}</a></h3>
    <p class="case__lead">{e(tf['summary'])}</p>
    <p>{e(tf['card'])}</p>
    {links_html(f, lang)}
  </div>
</article>'''

    rows = []
    for i, p in enumerate(released[1:]):
        tp = p[lang]
        flip = ' case--flip' if i % 2 else ''
        # logos y fotos recortadas van a su tamano, sin recuadro alrededor
        compact = p['image'].endswith('icon.png') or p['image'] in CUTOUTS
        if compact:
            flip += ' case--compact'
            ev = ''
        else:
            ev = ' evidence'
        media = img_tag(p['image'], '', prefix, small=True)
        rows.append(f'''
<article class="case case--row folder{flip}">
  <p class="folder__tab">{label(p)}</p>
  {stamp(p, t, ' stamp--big')}
  <a class="case__media{ev}" href="{href(p)}" tabindex="-1" aria-hidden="true">{media}</a>
  <div class="case__text">
    <h3><a href="{href(p)}">{e(p['title'])}</a></h3>
    <p>{e(tp['card'])}</p>
  </div>
</article>''')

    opens = []
    for p in open_:
        tp = p[lang]
        media = (f'<a class="case__media evidence" href="{href(p)}" tabindex="-1" aria-hidden="true">{img_tag(p["image"], "", prefix, small=True)}</a>'
                 if p['image'] else
                 f'<a class="case__media case__glyph" href="{href(p)}" tabindex="-1" aria-hidden="true"><span lang="ja">{p["glyph"]}</span></a>'
                 if p.get('glyph') else '')
        opens.append(f'''
<article class="case pincard">
  <span class="pin" aria-hidden="true"></span>
  {stamp(p, t, ' stamp--big')}
  <p class="pincard__label">{label(p)}</p>
  {media}
  <h3><a href="{href(p)}">{e(p['title'])}</a></h3>
  <p>{e(tp['card'])}</p>
</article>''')
    # tablon de corcho: las dos fichas abiertas y una nota en medio, unidas con hilo rojo (site.js)
    board = opens[0] + f'<p class="note"><span class="pin" aria-hidden="true"></span>{e(t["board_note"])}</p>' + ''.join(opens[1:])

    tools = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in t['tools'])
    how = ''.join(f'<p>{e(x)}</p>' for x in t['how'])
    main = f'''
<section class="intro">
  <div class="intro__inner">
    <img class="avatar" src="{prefix}img/avatar.png" alt="" width="512" height="512">
    <div>
      <h1>ducktectif</h1>
      <p class="bio">{e(t['bio'])}</p>
      <p class="intro__links"><a href="{GITHUB}">{e(t['profile_github'])}</a> <a href="{CURSEFORGE}">{e(t['profile_curseforge'])}</a> <a href="{KOFI}">{e(t['profile_kofi'])}</a></p>
    </div>
    <dl class="badge" aria-label="{e(t['badge'])}">
      <div><dt>{e(t['badge_closed'])}</dt><dd>{len(released)}</dd></div>
      <div><dt>{e(t['badge_open'])}</dt><dd>{len(open_)}</dd></div>
      <div class="badge__wide"><dt>{e(t['badge_spec'])}</dt><dd>{e(t['badge_spec_val'])}</dd></div>
    </dl>
  </div>
</section>
<section id="cases" class="section">
  <svg class="trailmap" aria-hidden="true"></svg>
  <div class="section__head">
    <h2>{trail()}{e(t['cases_title'])}</h2>
    <p>{e(t['cases_intro'])}</p>
  </div>
  {featured}
  <h3 class="group">{e(t['solved'])}</h3>
  <div class="rows">{''.join(rows)}</div>
  <div class="open">
    <h3 class="group">{e(t['open'])}</h3>
    <p class="open__intro">{e(t['open_intro'])}</p>
    <div class="wanted">
      <div>
        <p class="wanted__title">{e(t['wanted_title'])}</p>
        <p>{e(t['open_testers'])}</p>
      </div>
      <a class="btn btn--wanted" href="testers.html">{e(t['testers_btn'])}</a>
    </div>
    <div class="board"><svg class="threads" aria-hidden="true"></svg>{board}</div>
  </div>
</section>
<section id="how" class="section how">
  <h2>{trail()}{e(t['how_title'])}</h2>
  <div class="how__cols indexcard">
    <div class="how__text">{how}</div>
    <div>
      <h3>{e(t['tools_title'])}</h3>
      <dl class="tools">{tools}</dl>
    </div>
  </div>
</section>
{tips_section(lang)}'''
    other = f'{"../" if lang == "es" else "es/"}index.html'
    return page(lang, t['title'], t['description'], '', main, prefix, other)


def project_page(p, lang):
    t = UI[lang]
    tp = p[lang]
    prefix = '../../' if lang == 'es' else '../'
    i = PROJECTS.index(p)
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    home_href = '../index.html'
    # las apps que buscan testers enlazan a la pagina de inscripcion
    tester_link = [('../testers.html', {lang: t['testers_btn']}, 'wanted')] if p['slug'] in TESTER_GROUPS else []
    hero = ''
    if p['hero']:
        hero = f'<figure class="hero">{img_tag(p["hero"], "", prefix, eager=True)}</figure>'
    elif p.get('glyph'):
        hero = f'<figure class="hero hero--icon case__glyph" aria-hidden="true"><span lang="ja">{p["glyph"]}</span></figure>'
    elif p['image']:
        hero = f'<figure class="hero hero--icon">{img_tag(p["image"], "", prefix, eager=True)}</figure>'
    sections = ''.join(f'<section><h2>{e(h)}</h2>{body_html(items)}</section>' for h, items in tp['sections'])
    facts = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in tp['facts'])
    gallery = ''
    if p['gallery']:
        figs = []
        for n, (key, alt_en, alt_es, *egg) in enumerate(p['gallery'], 1):
            alt = alt_en if lang == 'en' else alt_es
            pic = img_tag(key, alt, prefix, small=True)
            if egg:
                # puerta escondida: una zona invisible encima de un detalle de la foto (ver content.py)
                x, y, w, h, dest = egg[0]
                pic = (f'<span class="egg">{pic}<a class="egg__door" href="{prefix}{dest}" tabindex="-1" aria-hidden="true" '
                       f'style="left:{x}%;top:{y}%;width:{w}%;height:{h}%"></a></span>')
            # las fotos no se abren en grande: se ven bien a este tamaño
            figs.append(f'<figure><div class="evidence">{pic}</div>'
                        f'<figcaption><b>{e(t["exhibit"])} {n}.</b> {e(alt)}</figcaption></figure>')
        gallery = f'<section class="gallery"><h2>{e(t["gallery"])}</h2><div class="gallery__grid">{"".join(figs)}</div></section>'
    model, head = '', ''
    if p.get('model3d'):
        h, lead, tab, wait, err = p['model3d'][lang]
        head = f'\n<link rel="stylesheet" href="{prefix}montaje/montaje-3d.css">'
        # site.js descarga el visor al acercarse a la seccion y lo monta en lugar del aviso de carga
        model = f'''<section class="model3d" aria-labelledby="model3d-{p['slug']}">
    <h2 id="model3d-{p['slug']}">{e(h)}</h2>
    <p>{e(lead)}</p>
    <div class="model3d__folder">
      <p class="model3d__tab" aria-hidden="true">{e(tab)}</p>
      <div class="model3d__viewer" data-model3d="{prefix}montaje/montaje-3d.js" data-lang="{lang}" data-error="{e(err)}">
        <p class="model3d__wait">{e(wait)}</p>
      </div>
    </div>
  </section>
  '''
    main = f'''
<article class="project">
  <p class="crumb"><a href="{home_href}#cases">{e(t['back'])}</a></p>
  <header class="project__head">
    <p class="case__num">{t['case']} {i + 1:02d} {stamp(p, t)}</p>
    <h1>{e(p['title'])}</h1>
    <p class="case__lead">{e(tp['summary'])}</p>
    {links_html(p, lang, extra=tester_link)}
  </header>
  {hero}
  <div class="project__body">
    <div class="project__text">{sections}</div>
    <aside class="facts" aria-labelledby="facts-{p['slug']}">
      <h2 id="facts-{p['slug']}">{e(t['facts'])}</h2>
      <dl>{facts}<div><dt>{'Year' if lang == 'en' else 'Año'}</dt><dd>{p['year']}</dd></div></dl>
    </aside>
  </div>
  {model}{gallery}
  <nav class="next" aria-label="{e(t['next'])}">
    {trail()}<a href="{nxt['slug']}.html"><span>{e(t['next'])}</span> {e(nxt['title'])}</a>
  </nav>
</article>'''
    other = f'../../projects/{p["slug"]}.html' if lang == 'es' else f'../es/projects/{p["slug"]}.html'
    return page(lang, f'{p["title"]} · ducktectif', tp['summary'], f'projects/{p["slug"]}.html', main, prefix, other, head)


def group_url(slug):
    """URL de invitacion del grupo de testers, o None si aun es el marcador PENDIENTE."""
    url = TESTER_GROUPS.get(slug, '')
    return None if url.startswith('PENDIENTE') else url


def tips_section(lang):
    """Buzon de pistas: enlace al formulario de opiniones, ideas y fallos."""
    tt = UI[lang]['tips']
    if TIPS_FORM.startswith('PENDIENTE'):
        # TODO: el formulario aun no existe; boton desactivado hasta poner su URL en TIPS_FORM (content.py)
        btn = (f'<button class="btn btn--soon" type="button" disabled>{e(tt["soon"])}</button>'
               f'<span class="tester__soon">{e(tt["soon_note"])}</span>')
    else:
        btn = f'<a class="btn btn--primary" href="{e(TIPS_FORM)}">{e(tt["btn"])}</a>'
    return f'''
<section id="tips" class="section tips" aria-labelledby="tips-title">
  <div class="tipbox">
    <span class="tipbox__slot" aria-hidden="true"></span>
    <h2 id="tips-title">{e(tt['title'])}</h2>
    <p>{e(tt['lead'])}</p>
    <p class="tipbox__note">{e(tt['note'])}</p>
    <p class="links">{btn}</p>
  </div>
</section>'''


def testers_page(lang):
    t = UI[lang]
    tt = t['testers']
    prefix = '../' if lang == 'es' else ''
    apps = []
    for i, p in enumerate(PROJECTS):
        if p['slug'] not in TESTER_GROUPS:
            continue
        tp = p[lang]['tester']
        href = f'projects/{p["slug"]}.html'
        if p['image']:
            media = f'<a class="case__media evidence" href="{href}" tabindex="-1" aria-hidden="true">{img_tag(p["image"], "", prefix, small=True)}</a>'
        else:
            media = f'<a class="case__media case__glyph" href="{href}" tabindex="-1" aria-hidden="true"><span lang="ja">{p["glyph"]}</span></a>'
        url = group_url(p['slug'])
        if url:
            join = (f'<p class="links"><a class="btn btn--primary" href="{e(url)}" '
                    f'aria-label="{e(tt["join_aria"].format(app=p["title"]))}">{e(tt["join"])}</a>'
                    f'<span class="tester__soon">{e(tt["signin"])}</span></p>')
        else:
            # TODO: el grupo aun no existe; boton desactivado hasta poner su URL en TESTER_GROUPS (content.py)
            join = (f'<p class="links"><button class="btn btn--soon" type="button" disabled>{e(tt["soon"])}</button>'
                    f'<span class="tester__soon">{e(tt["soon_note"])}</span></p>')
        apps.append(f'''
<section class="folder tester" aria-labelledby="t-{p['slug']}">
  <p class="folder__tab">{t['case']} {i + 1:02d}</p>
  {media}
  <h2 id="t-{p['slug']}"><a href="{href}">{e(p['title'])}</a></h2>
  <p>{e(tp['pitch'])}</p>
  <p class="tester__needs"><b>{e(tt['needs'])}:</b> {e(tp['needs'])}</p>
  {join}
</section>''')
    steps = ''.join(f'<li>{e(x)}</li>' for x in tt['steps'])
    facts = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in tt['facts'])
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in tt['faq'])
    main = f'''
<article class="project testers">
  <p class="crumb"><a href="index.html#cases">{e(t['back'])}</a></p>
  <header class="project__head">
    <h1>{trail()}{e(tt['h1'])} <span class="h1__aside">{e(tt['h1_aside'])}</span></h1>
    <p class="case__lead">{e(tt['lead'])}</p>
    <p>{e(tt['groups_note'])}</p>
  </header>
  <div class="testers__apps">{''.join(apps)}</div>
  <section class="testers__how indexcard" aria-labelledby="t-how">
    <div>
      <h2 id="t-how">{e(tt['how_title'])}</h2>
      <ol class="steps">{steps}</ol>
    </div>
    <div>
      <h2>{e(tt['facts_title'])}</h2>
      <dl class="tools">{facts}</dl>
    </div>
  </section>
  <section class="faq" aria-labelledby="t-faq">
    <h2 id="t-faq">{trail()}{e(tt['faq_title'])}</h2>
    {faq}
  </section>
</article>
{tips_section(lang)}'''
    other = '../testers.html' if lang == 'es' else 'es/testers.html'
    return page(lang, tt['title'], tt['description'], 'testers.html', main, prefix, other)


def main():
    for lang in ('en', 'es'):
        base = DOCS if lang == 'en' else DOCS / 'es'
        (base / 'projects').mkdir(parents=True, exist_ok=True)
        (base / 'index.html').write_text(home(lang), encoding='utf-8')
        for p in PROJECTS:
            (base / 'projects' / f'{p["slug"]}.html').write_text(project_page(p, lang), encoding='utf-8')
        (base / 'testers.html').write_text(testers_page(lang), encoding='utf-8')
    for name in ('style.css', 'site.js'):
        (DOCS / name).write_text((ROOT / 'src' / name).read_text(encoding='utf-8'), encoding='utf-8')
    (DOCS / '.nojekyll').write_text('')
    # visor 3D del montaje del tamagotchi: modulo ya compilado en src/montaje/ (ver content.py, 'model3d')
    shutil.rmtree(DOCS / 'montaje', ignore_errors=True)
    if (ROOT / 'src' / 'montaje').is_dir():
        shutil.copytree(ROOT / 'src' / 'montaje', DOCS / 'montaje')
    # verificacion de Google Search Console: no borrar o se pierde la propiedad
    (DOCS / 'google23688cb4de7e7127.html').write_text('google-site-verification: google23688cb4de7e7127.html')
    # clave publica de IndexNow: Bing la lee para aceptar los avisos de paginas nuevas
    (DOCS / '3c85fc16312dd2f58e9903f5c841a142.txt').write_text('3c85fc16312dd2f58e9903f5c841a142')
    urls = ['/', '/es/', '/testers.html', '/es/testers.html'] + [f'/projects/{p["slug"]}.html' for p in PROJECTS] + [f'/es/projects/{p["slug"]}.html' for p in PROJECTS]
    (DOCS / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                      + ''.join(f'<url><loc>{SITE}{u}</loc></url>\n' for u in urls) + '</urlset>\n')
    (DOCS / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
    print('docs/ generado')


if __name__ == '__main__':
    main()
