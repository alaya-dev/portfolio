"""Génère index.html. Modifier les projets ici puis : python3 build.py"""
from html import escape as e
from pathlib import Path
from PIL import Image
D=Path(__file__).parent
size=lambda n:Image.open(D/f'img/{n}.webp').size
def img(n,alt,link=True):
    w,h=size(n);t=f'<img src="img/{n}.webp" width="{w}" height="{h}" alt="{e(alt)}">'
    return f'<a class="zoom" href="img/{n}.webp" aria-label="Agrandir : {e(alt)}">{t}</a>' if link else t
P=[
('cleancos',"Clean’Cos",'Boutique en ligne de cosmétiques','https://clean-cos.com/',"Boutique de beauté et d’hygiène pour la Tunisie. Le client parcourt un catalogue organisé en catégories et sous-catégories, filtre par prix et commande avec paiement à la livraison. L’équipe gère produits, stock, prix et images depuis un espace d’administration.",'Laravel, Vue 3, MySQL',"la page d’accueil","le catalogue avec filtres"),
('passion',"Passion Cosmétique",'E-commerce, stage chez Almatech','https://passioncosmetic.com/',"Plateforme de vente de produits pour ongles, cheveux et soins : variantes de produits, packs, panier, commandes et administration. J’ai aussi contribué à la gestion des livraisons et au déploiement avec Docker sur un serveur VPS.",'Laravel 12, Vue 3, MySQL, Docker',"la page d’accueil","la boutique"),
('dental',"Dental Care (Denta Med)",'E-commerce pour professionnels dentaires','https://denta-med.tn/',"Boutique d’équipements, d’instruments et de consommables pour dentistes, cliniques et laboratoires. On cherche par catégorie, marque ou prix, puis on commande sans créer de compte et on paie à la livraison.",'Laravel 12, Vue 3, TypeScript, Redis',"la page d’accueil","les catégories"),
('fidelta',"Fedelta",'Cartes de fidélité digitales','https://fidelio.alwaysdata.net/',"Service en ligne qui remplace la carte à tampons en papier. Le commerçant enregistre un achat à la caisse, le client suit ses points et ses récompenses sur son téléphone, et le gérant consulte ses rapports. Disponible en français, arabe et anglais.",'Laravel 12, Vue 3, TypeScript',"la page d’accueil","la présentation des rapports"),
('schoolnet',"SchoolNet",'Gestion d’établissement scolaire','https://schoolnet.193-181-214-100.sslip.io/',"Un seul espace pour les inscriptions, la scolarité, les présences, les finances et les échanges avec les familles. Chaque utilisateur ne voit que ce qui le concerne. Interface en français, arabe et anglais.",'Laravel 12, Vue 3, TypeScript',"la page d’accueil","le tableau de bord de la direction, données de démonstration"),
('roue',"La roue de la chance",'Jeu promotionnel pour Votre Céramique','https://votreceramiq.vps.webdock.cloud/',"Le visiteur remplit un court formulaire, tourne la roue et peut gagner un code promo. Le tirage se fait côté serveur, avec une seule participation par personne. La boutique suit les participants et valide les codes dans son administration.",'Laravel 12, Vue 3, Inertia, Docker',"la roue et le formulaire","l’écran d’un gagnant"),
('doura',"Doura",'Location de voitures et de maisons',None,"Logiciel pour les agences de location en Tunisie : page de réservation, planning, contrats signés, cautions et états des lieux en photos. Les maisons peuvent se visiter à 360°. L’application s’installe sur téléphone.",'Laravel, Vue 3, TypeScript',"le planning des réservations","la comparaison de l’état des lieux"),
('aic',"AI Commerce",'Assistant de vente par IA',None,"Un assistant répond aux clients d’une boutique en ligne, propose des produits du catalogue et prépare la commande, créée seulement après confirmation du client. Un conseiller peut reprendre la conversation à tout moment.",'Laravel 12, Vue 3, Reverb, Gemini',"le tableau de bord, données de démonstration","la boîte de réception, données de démonstration"),
]
X2={'fidelta':('la caisse','les rapports'),'schoolnet':('l’emploi du temps','les finances'),'roue':('le tableau de bord administrateur','les codes promo'),'doura':('les cautions','la visite 360°'),'aic':('la connexion à une boutique','le chat de vente')}
def more(k,n):
    return '<div class="more">'+''.join(f'<figure>{img(f"{k}-{i}",f"{n} : {a}")}</figure>' for i,a in enumerate(X2[k],3))+'</div>' if k in X2 else ''
def shots(k,n,a,b):
    m=(D/f'img/{k}-m.webp').exists()
    return f'''<div class="shots{' withm' if m else ''}"><figure class="big">{img(k+'-1',f'{n} : {a}')}</figure><figure class="second">{img(k+'-2',f'{n} : {b}')}</figure>'''+(f'<figure class="phone">{img(k+"-m",f"{n} sur téléphone")}</figure>' if m else '')+'</div>'+more(k,n)
def text(n,s,u,d,t):
    l=f'<a class="visit" href="{u}" target="_blank" rel="noopener">Voir le site <span>{u.split("/")[2]}</span></a>' if u else '<p class="wip">En développement, pas encore en ligne</p>'
    return f'<div class="txt"><h3>{n}</h3><p class="kind">{s}</p><p>{d}</p><p class="tech">{t}</p>{l}</div>'
arts=[f'<article id="{k}">{text(n,s,u,d,t)}{shots(k,n,a,b)}</article>' for k,n,s,u,d,t,a,b in P]
taxi='<article id="taximoto">'+text('Taxi-Moto (TounsiRide)','Réservation de courses à moto',None,"Le client choisit sa destination, reçoit un prix calculé par le serveur et suit l’arrivée du chauffeur. Le chauffeur reçoit les demandes proches et gère ses courses. L’administration suit l’activité et valide les dossiers des chauffeurs.",'Vue 3, Laravel, Flutter, Supabase, Google Maps')+'<div class="phones">'+''.join(f'<figure>{img(f"taxi-{i}",f"TounsiRide : {a}")}</figure>' for i,a in enumerate(('choix de la destination','prix proposé','chauffeur en route','espace chauffeur','administration','course terminée','historique','nouvelle demande','courses et dispatch','gestion des chauffeurs'),1))+'</div></article>'
arts.insert(7,taxi)
X=[('CoCo','Plateforme étudiante en microservices, notifications en direct, appariement par apprentissage automatique et déploiement hybride OpenStack/Azure.','Spring Boot, Angular, Kubernetes'),
('SmartCashierKSA','Caisse et restauration : commandes par QR code, suivi en temps réel, rôles et tableaux de bord.','Laravel, Vue.js, Inertia.js'),
('Swapify','Gestion des utilisateurs et des réclamations, double authentification et contrôle des accès.','JavaFX, Symfony'),
('MedicusClinic','Suivi de santé avec tableau de bord interactif et rapports PDF. Stage à distance, 2025.','Next.js, MongoDB'),
('Annonces immobilières','Recherche avancée, réservation avec paiement Stripe et factures PDF. Projet de fin d’études chez Dev-On, 2024.','Laravel, Stripe'),
('Boutique Vibra Com','Catalogue, catégories, panier et tableau de bord d’administration. Nabeul, 2023.','Laravel')]
others=''.join(f'<li><h3>{a}</h3><p>{b}</p><p class="tech">{c}</p></li>' for a,b,c in X)
CSS='''
:root{--ink:#14203a;--soft:#515b70;--bg:#f4f5f3;--card:#fff;--line:#d5d9dc;--blue:#1f4fa3}
*{box-sizing:border-box;margin:0}html{scroll-behavior:smooth;scroll-padding-top:5rem}
body{font:1.0625rem/1.65 Figtree,system-ui,sans-serif;color:var(--ink);background:var(--bg)}
img{display:block;width:100%;height:auto}a{color:var(--blue);text-underline-offset:.2em}a:focus-visible{outline:3px solid var(--blue);outline-offset:3px}
.w{width:min(1180px,100% - 2.5rem);margin-inline:auto}
header{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line)}
header .w{display:flex;justify-content:space-between;align-items:center;min-height:4rem;gap:1rem}header a{color:var(--ink);text-decoration:none;font-weight:600}nav{display:flex;gap:1.6rem}nav a:hover{color:var(--blue)}
.hero{display:grid;grid-template-columns:1.5fr 1fr;gap:clamp(2rem,6vw,5.5rem);align-items:center;padding-block:clamp(2.5rem,7vw,5.5rem)}
.hero img{border-radius:14px;max-width:400px;margin-left:auto}
h1{font-size:clamp(2.5rem,6vw,4.4rem);line-height:1.04;letter-spacing:-.03em;font-weight:700;text-wrap:balance}
.hero p{font-size:1.2rem;color:var(--soft);max-width:36rem;margin-top:1.4rem}
.btns{display:flex;flex-wrap:wrap;gap:.8rem;margin-top:2rem}.btn{padding:.75rem 1.3rem;border-radius:8px;border:1.5px solid var(--ink);color:var(--ink);font-weight:600;text-decoration:none}.btn.p{background:var(--ink);color:#fff}.btn:hover{background:var(--blue);border-color:var(--blue);color:#fff}
h2{font-size:clamp(1.9rem,4vw,2.7rem);letter-spacing:-.02em;line-height:1.15}
article{padding-block:clamp(2.5rem,5vw,4.5rem);border-top:1px solid var(--line)}#projets>h2{margin-bottom:2rem}
.txt{display:grid;grid-template-columns:1fr 1.5fr;column-gap:3rem;row-gap:.5rem;margin-bottom:2rem}.txt>*{grid-column:2}.txt h3{grid-column:1;font-size:1.75rem;line-height:1.2;letter-spacing:-.015em}.txt .kind{grid-column:1;color:var(--soft)}.txt>p:nth-of-type(2){grid-row:1/span 2}
.tech{color:var(--soft);font-size:.97rem}.visit{font-weight:600;justify-self:start}.visit span{font-weight:400}.wip{color:var(--soft);font-style:italic}
figure{border:1px solid var(--line);border-radius:10px;overflow:hidden;background:var(--card)}
.shots{display:grid;grid-template-columns:1fr 1fr;gap:1rem;align-items:start}.shots.withm{grid-template-columns:1.62fr 1.62fr .47fr}
.shots .big img,.shots .second img{aspect-ratio:16/10;object-fit:cover;object-position:left top}
.shots.withm .phone img{aspect-ratio:500/1082;object-fit:cover}
.more{display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin-top:1rem}.more img{aspect-ratio:16/10;object-fit:cover;object-position:left top}
.zoom{display:block;cursor:zoom-in}dialog{margin:auto;border:0;padding:0;background:none;max-width:96vw;max-height:94vh}dialog::backdrop{background:#0b1120e0}dialog img{width:auto;max-width:96vw;max-height:94vh;border-radius:8px;cursor:zoom-out}
.phones{display:grid;grid-template-columns:repeat(5,1fr);gap:1rem}
.others{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:2.2rem 3rem;margin-top:2rem}.others h3{font-size:1.2rem}.others .tech{margin-top:.3rem}
section.b{padding-block:clamp(3rem,6vw,5rem);border-top:1px solid var(--line)}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:3rem 5rem}dl{margin-top:1.5rem}dt{font-weight:600}dd{color:var(--soft);margin:0 0 1rem}
footer{background:var(--ink);color:#fff;padding-block:clamp(3rem,6vw,5rem)}footer a{color:#fff}footer .mail{display:inline-block;font-size:clamp(1.25rem,3.6vw,2.2rem);font-weight:600;margin:1.2rem 0 1.6rem;overflow-wrap:anywhere}footer ul{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:.6rem 2rem}
@media(max-width:800px){.more{grid-template-columns:1fr}.hero{grid-template-columns:1fr}.hero img{margin:0;max-width:210px;order:-1}.hero>img{order:-1}.txt{display:block}.txt>*+*{margin-top:.6rem}.cols{grid-template-columns:1fr}
.shots.withm{grid-template-columns:1fr .29fr}.shots.withm .big{grid-column:1/-1}.shots.withm .second img{height:100%}.shots:not(.withm){grid-template-columns:1fr}
.phones{display:flex;overflow-x:auto;scroll-snap-type:x mandatory}.phones figure{flex:0 0 62%;scroll-snap-align:start}nav{gap:1rem}header .w>a{font-size:.95rem}}
@media(max-width:420px){nav a:nth-child(2){display:none}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
'''
HTML=f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Youssef Alaya, développeur Full Stack</title><meta name="description" content="Portfolio de Youssef Alaya : boutiques en ligne, logiciels métiers et applications web avec Laravel et Vue.js.">
<meta property="og:title" content="Youssef Alaya, développeur Full Stack"><meta property="og:description" content="Boutiques en ligne, logiciels métiers et applications web, avec captures et liens."><meta property="og:type" content="website">
<link rel="icon" href="img/youssef.webp"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Figtree:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>
<header><div class="w"><a href="#top">Youssef Alaya</a><nav aria-label="Navigation"><a href="#projets">Projets</a><a href="#parcours">Parcours</a><a href="#contact">Contact</a></nav></div></header>
<main id="top"><div class="w hero"><div><h1>Je crée des sites et des applications web</h1><p>Je suis Youssef Alaya, développeur Full Stack et élève ingénieur Cloud et DevOps à ESPRIT. Je réalise des boutiques en ligne et des logiciels métiers, du développement à la mise en ligne.</p><div class="btns"><a class="btn p" href="#projets">Voir mes projets</a><a class="btn" href="cv-youssef-alaya.pdf" download>Télécharger mon CV</a></div></div>{img('youssef','Portrait de Youssef Alaya',False)}</div>
<div class="w" id="projets"><h2>Projets</h2>{''.join(arts)}</div>
<section class="b"><div class="w"><h2>Autres réalisations</h2><ul class="others">{others}</ul></div></section>
<section class="b" id="parcours"><div class="w cols"><div><h2>Parcours</h2><dl><dt>Stagiaire ingénieur Full Stack, Almatech</dt><dd>Juillet–août 2026</dd><dt>Stagiaire développeur Next.js, MedicusClinic</dt><dd>Juillet–août 2025, à distance</dd><dt>Projet de fin d’études, Dev-On</dt><dd>Janvier–mai 2024, Tunis</dd><dt>Développeur web, Vibra Com</dt><dd>Juillet 2023, Nabeul</dd><dt>Cycle ingénieur Cloud &amp; DevOps, ESPRIT</dt><dd>En cours</dd><dt>Licence en développement web, ISET Kélibia</dt><dd>2021–2024</dd></dl></div>
<div><h2>Compétences</h2><dl><dt>Langages</dt><dd>PHP, JavaScript, TypeScript, Java</dd><dt>Frameworks</dt><dd>Laravel, Vue.js, Next.js, Angular, Symfony, Spring Boot</dd><dt>Bases de données</dt><dd>MySQL, PostgreSQL, MongoDB</dd><dt>Cloud et DevOps</dt><dd>Docker, Kubernetes, OpenStack, Azure, GitHub Actions, Ansible, Terraform, Prometheus, Grafana</dd><dt>Langues</dt><dd>Arabe (langue maternelle), français et anglais (intermédiaire)</dd></dl></div></div></section></main>
<footer id="contact"><div class="w"><h2>Parlons de votre projet</h2><a class="mail" href="mailto:youssef.alaya40@gmail.com">youssef.alaya40@gmail.com</a><ul><li><a href="tel:+21655667940">+216 55 667 940</a></li><li><a href="https://github.com/alaya-dev">GitHub</a></li><li><a href="https://www.linkedin.com/in/youssef-alaya/">LinkedIn</a></li></ul></div></footer><dialog aria-label="Photo agrandie"><img alt=""></dialog><script>
const d=document.querySelector('dialog'),i=d.querySelector('img');document.addEventListener('click',e=>{{const a=e.target.closest('.zoom');if(a){{if(e.ctrlKey||e.metaKey)return;e.preventDefault();i.src=a.href;i.alt=a.querySelector('img').alt;d.showModal()}}else if(d.open)d.close()}})</script></body></html>'''
(D/'index.html').write_text(HTML)
