"""Génère index.html (anglais), fr/index.html et ar/index.html.
Textes et projets : content.py. Styles : style.css. Script : app.js.
Après un changement : python3 build.py"""
from html import escape as e
from pathlib import Path
from PIL import Image
from content import P,UI,OTHERS,JOBS,SKILLS
D=Path(__file__).parent;URL='https://youssef-alaya.vercel.app';PATHS={'en':'/','fr':'/fr/','ar':'/ar/'};NAMES={'en':'English','fr':'Français','ar':'العربية'}
size=lambda p:Image.open(D/p.lstrip('/')).size
def pick(n,l):return f'{n}-{l}' if (D/f'img/{n}-{l}.webp').exists() else n
def shot(n,cap,name,l,lead=False):
    n=pick(n,l);src=f'/img/{n}.webp' if lead else f'/img/t/{n}.webp';w,h=size(src);k=' tall' if h>w else ''
    return f'<figure class="shot{k}"><a class="zoom" href="/img/{n}.webp"><img src="{src}" width="{w}" height="{h}" alt="{e(name)} : {e(cap)}" decoding="sync"></a><figcaption>{e(cap)}</figcaption></figure>'
CH='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>';OUT='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg>';X='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>'
def project(p,i,u):
    l=['en','fr','ar'][i];n=p['name'][i];s=p['shots'];k=p.get('lead',1)
    lead=''.join(shot(a,c[i],n,l,True) for a,c in s[:k]);rest=''.join(shot(a,c[i],n,l) for a,c in s[k:])
    link=f'<a class="visit" href="{p["url"]}" target="_blank" rel="noopener">{u["visit"]}{OUT}</a><p class="host" dir="ltr">{p["url"].split("/")[2]}</p>' if p['url'] else f'<p class="wip">{u["wip"]}</p>'
    return f'''<article id="{p['id']}" class="p" style="--b:{p['bg']};--f:{p['fg']}"><div class="w top"><div class="txt"><h3>{n}</h3><p class="kind">{p['kind'][i]}</p><p class="desc">{p['desc'][i]}</p><p class="tech"><bdi>{p['tech']}</bdi></p>{link}</div><div class="lead{' trio' if k>1 else ''}">{lead}</div></div>
<div class="reel"><div class="strip" tabindex="0" role="group" aria-label="{e(u['photos'])} : {e(n)}">{rest}</div><div class="w ctl"><button type="button" data-d="-1" aria-label="{u['prev']}">{CH}</button><button type="button" data-d="1" aria-label="{u['next']}">{CH}</button></div></div></article>'''
for i,l in enumerate(PATHS):
    u={k:v[i] for k,v in UI.items()}
    lang=''.join(f'<a href="{PATHS[x]}" lang="{x}" hreflang="{x}"'+(' aria-current="page"' if x==l else '')+f'>{NAMES[x]}</a>' for x in PATHS)
    alt=''.join(f'<link rel="alternate" hreflang="{x}" href="{URL}{PATHS[x]}">' for x in PATHS)+f'<link rel="alternate" hreflang="x-default" href="{URL}/">'
    idx=''.join(f'<li><a href="#{p["id"]}" style="--b:{p["bg"]};--f:{p["fg"]}">{p["short"][i]}</a></li>' for p in P)
    oth=''.join(f'<li><h3>{a[i]}</h3><p>{b[i]}</p><p class="tech"><bdi>{c}</bdi></p></li>' for a,b,c in OTHERS)
    job=''.join(f'<li><h3>{a[i]}</h3><p>{b[i]}</p></li>' for a,b in JOBS);sk=''.join(f'<div><dt>{a[i]}</dt><dd>{b[i] if isinstance(b,tuple) else "<bdi>"+b+"</bdi>"}</dd></div>' for a,b in SKILLS)
    html=f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{u['title']}</title><meta name="description" content="{e(u['meta'])}"><link rel="canonical" href="{URL}{PATHS[l]}">{alt}<meta property="og:title" content="{u['title']}"><meta property="og:description" content="{e(u['meta'])}"><meta property="og:type" content="website"><meta property="og:url" content="{URL}{PATHS[l]}"><meta property="og:image" content="{URL}/img/youssef.webp"><meta name="theme-color" content="#f5f5f2"><link rel="icon" href="/img/youssef.webp"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family={'Alexandria:wght@400;600;700' if l=='ar' else 'Archivo:wdth,wght@100..125,400..800'}&display=swap" rel="stylesheet"><link rel="stylesheet" href="/style.css"></head><body>
<a class="skip" href="#main">{u['skip']}</a><header><div class="w"><a class="me" href="#main">{u['me']}</a><nav class="sec" aria-label="{u['nav']}"><a href="#projects">{u['projects']}</a><a href="#about">{u['about']}</a><a href="#contact">{u['contact']}</a></nav><nav class="lang" aria-label="{u['lang']}">{lang}</nav></div></header>
<main id="main"><section class="hero w"><div><h1>{u['h1']}</h1><p>{u['intro']}</p><div class="btns"><a class="btn p1" href="mailto:youssef.alaya40@gmail.com">{u['cta']}</a><a class="btn" href="/cv-youssef-alaya.pdf" download>{u['cv']}</a></div></div><img src="/img/youssef.webp" width="400" height="400" alt="{u['portrait']}"></section>
<section id="projects"><h2 class="w">{u['projects']}</h2><ul class="index">{idx}</ul>{''.join(project(p,i,u) for p in P)}</section>
<section class="w plain"><h2>{u['others']}</h2><ul class="others">{oth}</ul></section>
<section class="w plain two" id="about"><div><h2>{u['about']}</h2><ul class="jobs">{job}</ul></div><div><h2>{u['skills']}</h2><dl>{sk}</dl></div></section></main>
<footer id="contact"><div class="w"><h2>{u['talk']}</h2><a class="mail" dir="ltr" href="mailto:youssef.alaya40@gmail.com">youssef.alaya40@gmail.com</a><ul><li><a dir="ltr" href="tel:+21655667940">+216 55 667 940</a></li><li><a href="https://github.com/alaya-dev">GitHub</a></li><li><a href="https://www.linkedin.com/in/youssef-alaya/">LinkedIn</a></li></ul></div></footer>
<dialog aria-label="{u['photo']}"><img src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" alt=""><p></p><button type="button" class="x" aria-label="{u['close']}">{X}</button><button type="button" class="a" data-d="-1" aria-label="{u['prev']}">{CH}</button><button type="button" class="z" data-d="1" aria-label="{u['next']}">{CH}</button></dialog><script src="/app.js" defer></script></body></html>'''
    f=D/PATHS[l].strip('/')/'index.html';f.parent.mkdir(exist_ok=True);f.write_text(html)
