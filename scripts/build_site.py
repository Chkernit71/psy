"""Render the buildless, GitHub Pages-compatible website: python3 scripts/build_site.py."""
from pathlib import Path
from html import escape
from urllib.parse import quote
import json
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
BASE = 'https://afafloudini.com'
WA = 'https://wa.me/212610098645?text=Bonjour%2C%20je%20souhaite%20prendre%20rendez-vous.'
MAP = 'https://www.google.com/maps/search/?api=1&amp;query=Psychologue+Loudini+Afaf+305+Boulevard+Bir+Anzarane+Casablanca'
SUP = 'https://suprh.com/cellule-decoute-psychologique/'
LODJ = 'https://www.lodj.ma/Seisme-au-Maroc-comprendre-l-impact-psychologique-avec-Dr-Afaf-Loudini_a78071.html'
LINKEDIN = 'https://ma.linkedin.com/in/afaf-loudini-447746131'
NAV = [('index.html','Accueil'),('departments.html','Accompagnements'),('afaf-loudini.html','Votre psychologue'),('articles.html','Interventions'),('localisation.html','Le cabinet')]

def button(label='Prendre rendez-vous', href=WA, secondary=False):
    return f'<a class="button{" secondary" if secondary else ""}" href="{href}">{label}</a>'

def photo(name, alt, cls='', eager=False):
    from PIL import Image
    w,h=Image.open(ROOT/'images'/name).size
    src = f'/images/{name}'
    if name == 'afaf-portrait.webp':
        src += '?v=242cb25'
    return f'<img class="{cls}" src="{src}" alt="{escape(alt)}" width="{w}" height="{h}" {"fetchpriority=\"high\"" if eager else "loading=\"lazy\""} decoding="async">'

def header(current):
    links=''.join(f'<a href="{"/" if f=="index.html" else "/"+f}"'+(' aria-current="page"' if f==current else '')+f'>{label}</a>' for f,label in NAV)
    return f'''<a class="skip-link" href="#main">Aller au contenu</a>
<div class="utility-bar"><div class="shell"><span>Cabinet de psychologie · Casablanca</span><a href="/ar.html" lang="ar" dir="rtl" class="language-link">العربية</a><a href="tel:+212610098645">Nous appeler : +212 610 09 86 45</a></div></div><header class="site-header"><div class="shell header-inner">
<a class="brand" href="/" aria-label="Afaf Loudini — Accueil"><img class="brand-logo" src="/images/logo_afaf_loudini.png" alt="" width="1176" height="807"><span>Afaf Loudini<small>Psychologue clinicienne</small></span></a>
<button class="menu-toggle" aria-expanded="false" aria-controls="navigation" type="button" hidden>Menu <span aria-hidden="true">☰</span></button>
<nav id="navigation" aria-label="Navigation principale">{links}<a class="nav-appointment" href="{WA}">Prendre rendez-vous</a></nav></div></header>'''

def footer():
    return f'''<footer class="site-footer"><div class="shell footer-grid"><div><a class="footer-brand" href="/" aria-label="Afaf Loudini — Accueil"><img class="footer-logo" src="/images/logo_afaf_loudini.png" alt="" width="1176" height="807"><span>Afaf Loudini<small>Psychologue clinicienne</small></span></a><p>Un espace pour être écouté.<br>Un temps pour avancer, à votre rythme.</p></div><div><h2>Le cabinet</h2><address>305, boulevard Bir Anzarane<br>Romandie 2, Tour Ryad, appartement 1<br>Maârif, Casablanca 20104</address><a href="{MAP}">Obtenir l’itinéraire</a></div><div><h2>Restons en contact</h2><a href="tel:+212610098645">+212 610 09 86 45</a><a href="mailto:afafloudini@gmail.com">afafloudini@gmail.com</a><div class="social-links"><a href="https://www.instagram.com/psy.loudiniafaf/">Instagram</a><a href="{LINKEDIN}">LinkedIn</a></div></div></div><div class="shell footer-bottom"><span>© <span data-year>2026</span> Afaf Loudini</span><span>Consultations sur rendez-vous</span><a href="/afaf-loudini.html">Votre psychologue</a><a href="/confidentialite.html">Confidentialité</a><a href="/localisation.html">Contact &amp; accès</a></div></footer>'''

def cta():
    return f'''<section class="closing shell"><div><span class="eyebrow">LE PREMIER PAS</span><h2>Et si l’on prenait<br>le temps d’en parler ?</h2><p>Contactez le cabinet pour convenir d’un premier rendez-vous.</p></div>{button()}</section>'''

SERVICES = [
('01','individuel','Consultation individuelle','Un temps pour vous','Enfants, adolescents et adultes : un espace pour mettre des mots sur ce qui vous préoccupe et explorer votre histoire, à votre rythme.'),
('02','couple','Thérapie de couple à Casablanca','Retrouver le dialogue','Un accompagnement pour aborder les difficultés de communication, les tensions et les questions qui traversent la relation.'),
('03','famille','Consultation familiale à Casablanca','Comprendre les liens','Des consultations avec la famille ou un proche lorsque leur présence peut aider à comprendre les difficultés rencontrées.'),
('04','distance','Psychologue en ligne à Casablanca','Garder le lien','Des consultations en ligne, en visioconférence, avec Afaf Loudini. Les modalités et la pertinence de ce format sont à convenir directement avec le cabinet.'),
('05','jeunes','Groupes de parole · jeunes','Faire place à la parole','Des échanges pour les collégiens et lycéens autour des relations, du harcèlement, des addictions et des difficultés scolaires.'),
('06','organisations','Groupes & organisations','Penser le collectif','Des espaces de parole en entreprise et en institution autour du stress, de l’épuisement professionnel et des relations au travail.')]

SERVICE_DETAILS = {
    'individuel': 'Le premier échange permet d’exprimer ce qui vous amène et de poser vos questions. La suite du travail se discute avec Afaf Loudini, selon votre situation.',
    'couple': 'Les échanges peuvent porter sur les tensions et les difficultés de dialogue dans la relation. Le premier contact permet de présenter votre demande et de connaître les modalités d’une consultation de couple.',
    'famille': 'La présence d’un proche peut faire partie de l’accompagnement lorsque la situation le justifie. Contactez le cabinet pour présenter votre demande et discuter du cadre adapté à votre famille.',
    'distance': 'Avant de fixer une séance en visioconférence, échangez avec le cabinet sur votre demande. La pertinence du format à distance et ses modalités pratiques sont à convenir directement avec Afaf Loudini.',
    'jeunes': 'Ces espaces de parole abordent les préoccupations des collégiens et des lycéens. Contactez le cabinet pour vous renseigner sur les modalités d’organisation et présenter le contexte de votre demande.',
    'organisations': 'Les échanges portent sur les difficultés rencontrées dans le collectif. Pour une demande en entreprise ou en institution, présentez votre contexte au cabinet afin de discuter des modalités.'
}

def service_icon(slug):
    paths = {
        'individuel': '<circle cx="24" cy="17" r="7"/><path d="M11 40v-4c0-7 6-12 13-12s13 5 13 12v4"/>',
        'couple': '<path d="M24 40S7 30 7 18a9 9 0 0 1 17-4 9 9 0 0 1 17 4c0 12-17 22-17 22Z"/>',
        'famille': '<circle cx="14" cy="16" r="5"/><circle cx="34" cy="16" r="5"/><circle cx="24" cy="27" r="5"/><path d="M4 34v-3a10 10 0 0 1 14-9m12 0a10 10 0 0 1 14 9v3M14 43v-2a10 10 0 0 1 20 0v2"/>',
        'distance': '<rect x="5" y="11" width="27" height="27" rx="6"/><path d="m32 21 11-7v21l-11-7"/>',
        'jeunes': '<path d="M39 26a15 15 0 0 1-15 13h-5L9 44l2-12a15 15 0 1 1 28-6Z"/><path d="M16 23h16m-16 7h9"/>',
        'organisations': '<circle cx="24" cy="13" r="5"/><circle cx="9" cy="23" r="4"/><circle cx="39" cy="23" r="4"/><path d="M14 36v-3a10 10 0 0 1 20 0v3M2 39v-4a7 7 0 0 1 9-7m26 0a7 7 0 0 1 9 7v4"/>',
    }
    return f'<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths[slug]}</svg>'

def service_cards(full=False):
    items = SERVICES if full else [SERVICES[0], SERVICES[1], SERVICES[3]]
    heading = 'h2' if full else 'h3'
    cards = []
    for _, slug, title, subtitle, description in items:
        detail = f'<p class="service-detail">{SERVICE_DETAILS[slug]}</p>' if full else ''
        label = 'Demander un rendez-vous' if full else 'Découvrir cet accompagnement'
        href = WA if full else '/departments.html#' + slug
        cards.append(f'''<article class="service-card" id="{slug}"><div class="service-icon">{service_icon(slug)}</div><span class="eyebrow">{subtitle}</span><{heading}>{title}</{heading}><p>{description}</p>{detail}<a class="text-link" href="{href}">{label}</a></article>''')
    return '<div class="service-grid">' + ''.join(cards) + '</div>'

def faq():
    items=[('Comment prendre rendez-vous ?','Vous pouvez écrire au cabinet sur WhatsApp ou appeler le +212 610 09 86 45. Le créneau est confirmé directement avec Afaf Loudini.'),('Puis-je consulter à distance ?','Des consultations en visioconférence sont proposées. Contactez le cabinet pour échanger sur les modalités et vérifier si ce format convient à votre situation.'),('Quels sont les tarifs et la durée d’une séance ?','Les tarifs, la durée et les modalités de consultation sont à préciser avec le cabinet lors de la prise de rendez-vous.'),('Où se trouve le cabinet ?','Au 305 boulevard Bir Anzarane, résidence Romandie 2, Tour Ryad, appartement 1, dans le quartier Maârif à Casablanca.')]
    return '<section class="section shell faq-layout"><div><span class="eyebrow">AVANT DE VENIR</span><h2>Quelques repères<br>pour commencer.</h2></div><div class="faq-list">'+''.join(f'<details><summary>{q}<span aria-hidden="true">+</span></summary><p>{a}</p></details>' for q,a in items)+'</div></section>'

def intro(kicker,title,text):
    return f'<section class="page-intro shell"><span class="eyebrow">{kicker}</span><h1>{title}</h1><p class="lead">{text}</p></section>'

CABINET_PHOTOS = [
    ('cabinet-consultation.webp', 'L’espace de consultation', 'Espace de consultation du cabinet Afaf Loudini à Casablanca, avec canapé et fauteuils', 'غرفة الاستشارة', 'غرفة الاستشارة في عيادة Afaf Loudini بالدار البيضاء، مع أريكة ومقاعد'),
    ('cabinet-bureau.webp', 'Le bureau', 'Pièce du cabinet avec bureau, fauteuils et bibliothèque', 'المكتب', 'غرفة في العيادة تضم مكتباً ومقاعد ورفوفاً للكتب'),
    ('cabinet-salon.webp', 'Le salon', 'Salon du cabinet avec canapés bleus et table basse', 'الصالون', 'صالون العيادة مع أرائك زرقاء وطاولة'),
    ('cabinet-entree.webp', 'L’entrée de l’immeuble', 'Entrée de l’immeuble avec escalier et plaque du cabinet Afaf Loudini', 'مدخل المبنى', 'مدخل المبنى مع الدرج واللوحة التي تحمل اسم عيادة Afaf Loudini'),
]


def cabinet_gallery(language='fr'):
    if language == 'ar':
        label, title, description = 'صور العيادة', 'تعرّف على المكان قبل زيارتك.', 'صور للغرف ومدخل المبنى الذي توجد فيه العيادة في حي المعاريف بالدار البيضاء.'
    else:
        label, title, description = 'LE CABINET EN IMAGES', 'Un premier regard<br>sur le cabinet.', 'Découvrez les espaces du cabinet au Maârif et l’entrée de l’immeuble avant votre visite.'
    figures = []
    for index, (filename, caption_fr, alt_fr, caption_ar, alt_ar) in enumerate(CABINET_PHOTOS):
        caption, alt = (caption_ar, alt_ar) if language == 'ar' else (caption_fr, alt_fr)
        figures.append(f'<figure>{photo(filename, alt, eager=language == "fr" and index == 0)}<figcaption>{caption}</figcaption></figure>')
    return f'''<section class="shell cabinet-gallery" id="cabinet-photos"><div class="section-heading"><div><span class="eyebrow">{label}</span><h2>{title}</h2><p class="lead">{description}</p></div></div><div class="cabinet-photo-grid">{''.join(figures)}</div></section>'''

home=f'''<section class="hero-section"><div class="hero shell"><div class="hero-copy"><div class="eyebrow">PSYCHOLOGUE CLINICIENNE · CASABLANCA</div><h1 class="local-heading">Psychologue à Casablanca,<br><span class="accent">au Maârif.</span></h1><p class="hero-tagline">Un espace à vous. Une écoute qui fait du bien.</p><p class="lead">Afaf Loudini, psychologue clinicienne à Casablanca Maârif, vous reçoit sur rendez-vous pour des consultations individuelles, de couple ou en ligne, afin de mettre des mots sur vos difficultés et d’avancer à votre rythme.</p><div class="actions">{button()}{button("Découvrir les accompagnements", "/departments.html", True)}</div><div class="hero-note">Au cabinet, à Casablanca Maârif, ou à distance.</div></div><figure class="hero-visual"><div class="hero-image-frame">{photo('afaf-conference.webp','Afaf Loudini lors d’une intervention à SUP’RH',eager=True)}</div><figcaption><img src="/images/logo_afaf_loudini.png" alt="" width="1176" height="807"><span>Afaf Loudini<small>Psychologue clinicienne</small></span></figcaption><div class="hero-image-label">Écouter. Comprendre. Accompagner.</div></figure></div></section>
<div class="welcome-strip"><div class="shell"><span>À chaque étape de la vie,<br><strong>une place pour votre parole.</strong></span><span>Enfants & adolescents<small>Grandir, se construire, se comprendre.</small></span><span>Adultes<small>Prendre un temps pour soi.</small></span><span>Couples & familles<small>Comprendre les liens, renouer le dialogue.</small></span></div></div>
<section class="section shell" id="accompagnements"><div class="section-heading"><div><span class="eyebrow">LES ACCOMPAGNEMENTS</span><h2>Votre histoire est unique.<br>Votre accompagnement aussi.</h2></div><a class="text-link" href="/departments.html">Tous les accompagnements</a></div>{service_cards()}</section>
<section class="about-band" id="about"><div class="shell about-grid"><div class="portrait-wrap">{photo('afaf-portrait.webp','Portrait d’Afaf Loudini, psychologue clinicienne')}<span class="portrait-caption">Une rencontre, avant tout.</span></div><div><span class="eyebrow">AFAF LOUDINI</span><h2>La personne,<br>au cœur de l’écoute.</h2><p class="lead">Psychologue clinicienne à Casablanca, j’accueille la parole de chacun avec attention, dans le respect de son histoire et de sa singularité.</p><p>Mon parcours associe la psychologie clinique, la psychopathologie du bébé et de l’adolescent, ainsi que l’ethnopsychanalyse. Il nourrit un travail auprès des personnes, des familles et des groupes.</p><a class="button light" href="/afaf-loudini.html">Découvrir mon parcours</a></div></div></section>
<section class="section shell"><div class="section-heading"><div><span class="eyebrow">AU-DELÀ DU CABINET</span><h2>Partager, transmettre,<br>ouvrir la conversation.</h2></div><a class="text-link" href="/articles.html">Toutes les interventions</a></div><div class="editorial-grid"><a class="editorial-card" href="/articles.html#conferences">{photo('afaf-eventure.webp','Afaf Loudini prenant la parole lors de la conférence Eventure')}<span class="eyebrow">CONFÉRENCES & SENSIBILISATION</span><h3>Faire une place à la santé mentale.</h3><span class="text-link">Découvrir les interventions</span></a><a class="editorial-card" href="{LODJ}">{photo('afaf-entretien.webp','Illustration de l’entretien d’Afaf Loudini dans L’ODJ')}<span class="eyebrow">DANS LES MÉDIAS · L’ODJ</span><h3>Parler de l’impact psychologique du séisme.</h3><span class="text-link">Lire l’entretien</span></a></div></section>
{faq()}
<section class="visit-band" id="nous_trouver"><div class="shell visit-grid"><div><span class="eyebrow">LE CABINET · CASABLANCA</span><h2>Un rendez-vous<br>au cœur du Maârif.</h2></div><div><p>305, boulevard Bir Anzarane<br>Romandie 2, Tour Ryad, appartement 1<br>Casablanca 20104</p><a class="text-link" href="/localisation.html">Préparer votre visite</a></div><a class="button secondary" href="{MAP}">Voir l’itinéraire</a></div></section>{cta()}'''

def audience_sections():
    return '''<section class="section shell audience-section"><div class="section-heading"><div><span class="eyebrow">ENFANTS & ADOLESCENTS</span><h2>Un accompagnement<br>à chaque âge.</h2></div></div><div class="audience-grid"><article id="enfant"><h3>Psychologue pour enfant à Casablanca</h3><p>Afaf Loudini reçoit les enfants en consultation individuelle au Maârif. Lors de la prise de contact, vous pouvez préciser l’âge de votre enfant, ce qui motive votre demande et vos questions sur l’organisation de la consultation.</p><p>Si votre demande concerne les relations dans la famille ou la présence d’un proche, vous pouvez aussi en parler au cabinet pour discuter des modalités adaptées.</p><a class="text-link" href="/departments.html#famille">Découvrir les consultations en famille</a></article><article id="adolescent"><h3>Psychologue pour adolescent à Casablanca</h3><p>Les adolescents peuvent être reçus en consultation individuelle. Le premier échange permet de présenter la demande et de discuter de la suite avec Afaf Loudini.</p><p>Des groupes de parole pour les collégiens et lycéens sont également présentés parmi les accompagnements. Pour une consultation individuelle ou une demande de groupe, contactez le cabinet afin de préciser votre besoin et les modalités.</p><a class="text-link" href="/departments.html#jeunes">Se renseigner sur les groupes de parole</a></article></div></section>'''

services=intro('LES ACCOMPAGNEMENTS','Consultations psychologiques<br><span class="accent">à Casablanca.</span>','Enfants, adolescents, adultes, couples et familles : Afaf Loudini propose différents accompagnements à Casablanca, au cabinet ou en ligne selon votre situation.')+f'''<section class="shell services-page">{service_cards(True)}<div class="context-links"><a class="text-link" href="/afaf-loudini.html">Faire connaissance avec votre psychologue</a><a class="text-link" href="/localisation.html">Adresse et contact du cabinet</a></div></section>{audience_sections()}<section class="section shell"><div class="section-heading"><div><span class="eyebrow">POUR COMMENCER</span><h2>Un premier contact,<br>tout simplement.</h2></div></div><div class="steps"><article><span>01</span><h3>Prendre contact</h3><p>Écrivez ou appelez le cabinet pour demander un rendez-vous et connaître les modalités.</p></article><article><span>02</span><h3>Faire connaissance</h3><p>Le premier échange permet d’exprimer ce qui vous amène et de poser vos questions, notamment sur la durée, le tarif et les modalités de la consultation.</p></article><article><span>03</span><h3>Construire la suite</h3><p>La suite de l’accompagnement se discute ensemble, en fonction de votre situation.</p></article></div></section>{faq()}{cta()}'''

articles=intro('INTERVENTIONS & MÉDIAS','Interventions et médias<br><span class="accent">d’Afaf Loudini.</span>','Retrouvez des échanges, des conférences et des interventions publiques d’Afaf Loudini.')+f'''<section class="shell article-feature">{photo('afaf-entretien.webp','Entretien avec Afaf Loudini sur les conséquences psychologiques du séisme',eager=True)}<div><span class="eyebrow">L’ODJ · 14 SEPTEMBRE 2023</span><h2>Séisme au Maroc :<br>l’impact psychologique.</h2><p>Dans cet entretien avec Basma Berrada, Afaf Loudini aborde les répercussions psychologiques du séisme et la place de l’accompagnement après un événement traumatique.</p>{button('Lire l’entretien',LODJ)}</div></section><section class="section shell" id="conferences"><div class="editorial-grid"><article class="editorial-card">{photo('afaf-eventure.webp','Intervention d’Afaf Loudini à la conférence Eventure')}<span class="eyebrow">UNIVERSITÉ · CASABLANCA</span><h2>Ouvrir le dialogue sur la santé mentale.</h2><p>Participation à l’événement « The Black and White Side of Mental Health », organisé par le Club Eventure le 13 mars 2023.</p><a class="text-link" href="https://fdc.ma/FDC/upLoadAvis/Avis626.pdf">Consulter le programme (PDF)</a></article><article class="editorial-card">{photo('afaf-2m.webp','Afaf Loudini sur le plateau de l’émission Les Experts sur 2M')}<span class="eyebrow">TÉLÉVISION · 2M</span><h2>Comprendre les difficultés de l’enfant.</h2><p>Une intervention dans l’émission « Les Experts » autour des troubles du comportement chez l’enfant.</p><a class="text-link" href="https://www.youtube.com/watch?v=9pzTwAKgcvc&amp;t=1906s">Voir l’émission</a></article><article class="editorial-card">{photo('afaf-universite.webp','Afaf Loudini lors d’une intervention universitaire')}<span class="eyebrow">RENCONTRES UNIVERSITAIRES</span><h2>Donner la parole aux étudiants.</h2><p>Retour en image sur une conférence à l’Université Euro-Méditerranéenne de Fès, consacrée à la dépression en milieu universitaire.</p></article><article class="editorial-card">{photo('afaf-conference.webp','Afaf Loudini lors d’une rencontre à SUP’RH')}<span class="eyebrow">SUP’RH · ÉCOUTE & TRANSMISSION</span><h2>Des espaces d’écoute dans la vie étudiante.</h2><p>La cellule d’écoute et les groupes de parole présentés par SUP’RH permettent d’aborder les difficultés vécues par les étudiants.</p><a class="text-link" href="{SUP}">Découvrir la cellule d’écoute</a></article></div></section>{cta()}'''

location=intro('CONTACT & ACCÈS','Cabinet de psychologie<br><span class="accent">à Casablanca Maârif.</span>','Le cabinet vous accueille sur rendez-vous dans le quartier Maârif, à Casablanca. Vous pouvez aussi vous renseigner sur les consultations à distance.')+cabinet_gallery()+f'''<section class="shell contact-grid"><div class="contact-panel"><span class="eyebrow">PRENDRE RENDEZ-VOUS</span><h2>Parlons-en.</h2><p>Pour les disponibilités, les tarifs et les modalités, contactez directement le cabinet.</p>{button('Écrire sur WhatsApp')}<a class="contact-number" href="tel:+212610098645">+212 610 09 86 45</a><a href="mailto:afafloudini@gmail.com">afafloudini@gmail.com</a><hr><h3>Adresse du cabinet</h3><address>305, boulevard Bir Anzarane<br>Romandie 2, Tour Ryad, appartement 1<br>Maârif, Casablanca 20104</address><a class="text-link" href="{MAP}">Ouvrir l’itinéraire</a><p class="small">Le rendez-vous est confirmé directement par le cabinet.</p></div><div class="map-panel"><iframe title="Localisation du cabinet Afaf Loudini à Casablanca" src="https://maps.google.com/maps?q=Psychologue%20Loudini%20Afaf%20305%20Bir%20Anzarane%20Casablanca&amp;z=15&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe><p>Quartier Maârif · Boulevard Bir Anzarane</p></div></section>{faq()}'''
notfound=intro('PAGE INTROUVABLE · 404','Prenons un autre<br><span class="accent">chemin.</span>','Cette page n’existe pas ou a changé d’adresse. Vous pouvez retrouver l’accueil ou contacter le cabinet.')+f'<div class="shell error-actions">{button("Retour à l’accueil","/")}{button("Contacter le cabinet","/localisation.html",True)}</div>'

profile = intro('VOTRE PSYCHOLOGUE', 'Afaf Loudini,<br><span class="accent">psychologue clinicienne.</span>', 'Un accompagnement à Casablanca Maârif, dans le respect de votre histoire et de votre singularité.') + f'''<section class="shell profile-layout"><figure class="profile-photo">{photo('afaf-portrait.webp', 'Afaf Loudini, psychologue clinicienne à Casablanca', eager=True)}<figcaption>Afaf Loudini · Psychologue clinicienne</figcaption></figure><div class="prose"><h2>Une écoute attentive à votre histoire.</h2><p>Psychologue clinicienne à Casablanca, Afaf Loudini accueille les enfants, les adolescents et les adultes. Le cabinet propose également des consultations de couple, avec la famille ou un proche, et à distance selon les modalités convenues ensemble.</p><h2>Parcours et domaines de travail</h2><p>Son parcours associe la psychologie clinique, la psychopathologie du bébé et de l’adolescent, ainsi que l’ethnopsychanalyse. Ces domaines nourrissent un travail auprès des personnes, des familles et des groupes.</p><p>La présentation de la cellule d’écoute de SUP’RH évoque son travail auprès des étudiants. Un entretien publié dans L’ODJ présente également plusieurs domaines de son parcours.</p><div class="context-links"><a class="text-link" href="{SUP}">Présentation de la cellule d’écoute SUP’RH</a><a class="text-link" href="{LODJ}">Entretien dans L’ODJ, septembre 2023</a></div><h2>Du premier échange à l’accompagnement</h2><p>Le premier contact permet d’exprimer votre demande et de connaître les modalités de consultation. La suite se discute avec vous, en fonction de votre situation.</p><div class="context-links"><a class="text-link" href="/departments.html">Choisir un accompagnement</a><a class="text-link" href="/localisation.html">Préparer votre venue au cabinet</a></div><h2>Prendre la parole, transmettre</h2><p>Les interventions d’Afaf Loudini comprennent des conférences, des rencontres universitaires et des échanges dans les médias autour de la santé mentale.</p><a class="text-link" href="/articles.html">Voir les interventions et références</a><p><a class="text-link" href="{LINKEDIN}">Consulter le profil professionnel LinkedIn</a></p></div></section>{cta()}'''

privacy = intro('INFORMATIONS DU SITE', 'Contact et<br><span class="accent">confidentialité.</span>', 'Quelques repères sur le fonctionnement de ce site et les services utilisés pour nous contacter.') + '''<section class="shell prose information-page"><h2>Le cabinet et le site</h2><p>Ce site présente l’activité du cabinet d’Afaf Loudini, psychologue clinicienne, au 305 boulevard Bir Anzarane, Romandie 2, Tour Ryad, appartement 1, Maârif, Casablanca 20104.</p><p>Pour une question sur les informations du site, contactez le cabinet au <a href="tel:+212610098645">+212 610 09 86 45</a> ou par e-mail à <a href="mailto:afafloudini@gmail.com">afafloudini@gmail.com</a>.</p><h2>Prendre contact</h2><p>Ce site ne comporte pas de formulaire de consultation ni de compte patient. Les boutons de rendez-vous ouvrent WhatsApp ; les liens de téléphone et d’e-mail ouvrent les applications correspondantes. Le cabinet confirme le rendez-vous directement avec vous.</p><p>Les échanges effectués dans ces applications suivent leurs propres conditions et règles de confidentialité. Pour une demande de rendez-vous, vous pouvez commencer par indiquer vos disponibilités et le format souhaité.</p><h2>Hébergement et services externes</h2><p>Les pages sont hébergées sur GitHub Pages. Les polices de caractères sont chargées depuis Google Fonts et la page de contact contient une carte Google Maps. Ces fournisseurs peuvent recevoir des données techniques lors du chargement de leurs services, notamment votre adresse IP et des informations sur votre navigateur.</p><p>Le code de ce site n’intègre pas de script de mesure d’audience ni de publicité. Cela ne décrit pas les traitements propres aux services externes ou à l’hébergeur.</p><h2>En savoir plus sur ces services</h2><ul><li><a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">Confidentialité chez GitHub</a></li><li><a href="https://policies.google.com/privacy?hl=fr">Règles de confidentialité de Google</a></li><li><a href="https://www.whatsapp.com/legal/privacy-policy">Politique de confidentialité de WhatsApp</a></li></ul><p><a class="text-link" href="/localisation.html">Coordonnées et accès au cabinet</a></p></section>'''

WA_AR = 'https://wa.me/212610098645?text=' + quote('مرحباً، أرغب في الاستفسار عن موعد للاستشارة.')
AR_SERVICES = [
    ('استشارة فردية', 'تستقبل Afaf Loudini الأطفال والمراهقين والبالغين للاستشارات الفردية. يتيح اللقاء الأول التعبير عن سبب طلب الاستشارة وطرح الأسئلة حول كيفية المتابعة.'),
    ('استشارات الأزواج والأسرة', 'يمكن أن تتناول الاستشارات صعوبات التواصل والتوترات في العلاقة، أو صعوبات تستدعي حضور الأسرة أو أحد المقربين. تُناقش طريقة المواكبة مباشرة مع الأخصائية.'),
    ('استشارة عن بُعد', 'تتوفر جلسات عبر الاتصال المرئي. يُرجى التواصل مع العيادة لمناقشة مدى ملاءمة هذا النوع من الاستشارة لحالتك وطريقة تنظيمه.')
]

def arabic_header():
    return f'''<a class="skip-link" href="#main">انتقل إلى المحتوى</a><header class="site-header arabic-site-header"><div class="shell header-inner"><a class="brand" href="/ar.html"><img class="brand-logo" src="/images/logo_afaf_loudini.png" alt="" width="1176" height="807"><span><bdi lang="fr">Afaf Loudini</bdi><small>أخصائية نفسية</small></span></a><nav aria-label="التنقل الرئيسي"><a href="#cabinet">العنوان والتواصل</a><a href="/" lang="fr">Français</a></nav></div></header>'''

def arabic_footer():
    return '''<footer class="site-footer"><div class="shell"><h2>عيادة <bdi lang="fr">Afaf Loudini</bdi></h2><address>305، شارع بئر أنزران، روماندي 2، برج الرياض، شقة 1<br>المعاريف، الدار البيضاء 20104</address><p><a href="tel:+212610098645"><bdi dir="ltr">+212 610 09 86 45</bdi></a><br><a href="mailto:afafloudini@gmail.com"><bdi dir="ltr">afafloudini@gmail.com</bdi></a></p><div class="context-links"><a href="/" lang="fr">Français</a><a href="/confidentialite.html">معلومات الخصوصية (بالفرنسية)</a></div><p>© <span data-year>2026</span> <bdi lang="fr">Afaf Loudini</bdi> · الاستقبال بموعد مسبق</p></div></footer>'''

arabic = f'''<section class="hero-section"><div class="shell hero arabic-hero"><div class="hero-copy"><span class="eyebrow">المعاريف · الدار البيضاء</span><h1>أخصائية نفسية<br><span class="accent">بالدار البيضاء، المعاريف.</span></h1><p class="lead"><bdi lang="fr">Afaf Loudini</bdi> أخصائية نفسية إكلينيكية تستقبلك بموعد مسبق في حي المعاريف بالدار البيضاء. تقدم استشارات فردية للأطفال والمراهقين والبالغين، واستشارات للأزواج والأسرة، وجلسات عن بُعد حسب الترتيبات المتفق عليها.</p><a class="button" href="{WA_AR}">الاستفسار عن موعد</a><p class="hero-note">في العيادة أو عن بُعد، حسب الحالة والترتيبات المتفق عليها.</p></div><figure class="hero-visual"><div class="hero-image-frame">{photo('afaf-conference.webp','Afaf Loudini خلال لقاء في SUP’RH',eager=True)}</div></figure></div></section><section class="section shell" id="accompagnements"><span class="eyebrow">الاستشارات</span><h2>مساحة للحديث عن الصعوبات التي تمر بها.</h2><div class="service-grid arabic-services">{''.join(f'<article class="service-card"><h3>{title}</h3><p>{text}</p><a class="text-link" href="{WA_AR}">الاستفسار عن الاستشارة</a></article>' for title,text in AR_SERVICES)}</div></section><section class="about-band"><div class="shell"><span class="eyebrow">عن الأخصائية</span><h2>الإنصات إلى قصتك وخصوصيتك.</h2><p>يجمع مسار <bdi lang="fr">Afaf Loudini</bdi> بين علم النفس الإكلينيكي وعلم النفس المرضي لدى الرضّع والمراهقين والتحليل النفسي الإثني. وتشارك أيضاً في لقاءات جامعية وتدخلات إعلامية حول الصحة النفسية.</p><a class="button light" href="/afaf-loudini.html">التعرف على المسار والمراجع (بالفرنسية)</a></div></section><section class="section shell faq-layout"><div><span class="eyebrow">قبل الموعد</span><h2>أسئلة عملية حول الاستشارة.</h2></div><div class="faq-list"><details><summary>كيف يمكن طلب موعد؟<span aria-hidden="true">+</span></summary><p>يمكنك الاتصال على <a href="tel:+212610098645"><bdi dir="ltr">+212 610 09 86 45</bdi></a> أو مراسلة العيادة عبر واتساب. يتم تأكيد الموعد مباشرة مع <bdi lang="fr">Afaf Loudini</bdi>.</p></details><details><summary>هل يمكن الاستشارة عن بُعد؟<span aria-hidden="true">+</span></summary><p>تتوفر جلسات عبر الاتصال المرئي. تُناقش طريقة تنظيمها ومدى ملاءمتها لحالتك مع العيادة قبل تحديد الموعد.</p></details><details><summary>ما مدة الجلسة وتكلفتها؟<span aria-hidden="true">+</span></summary><p>للاستفسار عن مدة الجلسة والتعرفة وطريقة الاستشارة، يُرجى التواصل مباشرة مع العيادة.</p></details></div></section>{cabinet_gallery("ar")}<section class="visit-band" id="cabinet"><div class="shell visit-grid"><div><span class="eyebrow">عنوان العيادة</span><h2>في قلب المعاريف<br>بالدار البيضاء.</h2></div><div><address>305، شارع بئر أنزران<br>روماندي 2، برج الرياض، شقة 1<br>المعاريف، الدار البيضاء 20104</address><p><bdi lang="fr">305 boulevard Bir Anzarane, Romandie 2, Tour Ryad, appartement 1, Casablanca 20104</bdi></p></div><a class="button secondary" href="{MAP}">عرض الموقع على الخريطة</a></div></section><section class="closing shell"><div><h2>الخطوة الأولى تبدأ بالتواصل.</h2><p>تواصل مع العيادة للاستفسار عن موعد وطريقة الاستشارة.</p></div><a class="button" href="{WA_AR}">التواصل عبر واتساب</a></section>'''

PAGES={
'index.html':('Psychologue Casablanca Maârif | Afaf Loudini','Afaf Loudini, psychologue à Casablanca Maârif : consultations pour enfants, adolescents, adultes, couples et familles, au cabinet ou en ligne. Rendez-vous.',home),
'departments.html':('Consultations psychologiques à Casablanca | Afaf Loudini','Consultations à Casablanca avec Afaf Loudini : enfants, adolescents, adultes, thérapie de couple, accompagnement familial et séances en ligne.',services),
'articles.html':('Interventions et médias | Afaf Loudini','Entretiens, conférences et interventions d’Afaf Loudini : L’ODJ, 2M, SUP’RH et sensibilisation à la santé mentale.',articles),
'localisation.html':('Cabinet de psychologie à Casablanca Maârif | Afaf Loudini','Contactez Afaf Loudini au +212 610 09 86 45. Cabinet au 305 boulevard Bir Anzarane, Romandie 2, Tour Ryad, Maârif, Casablanca.',location),
'afaf-loudini.html':('Afaf Loudini, psychologue clinicienne à Casablanca', 'Découvrez le parcours et les accompagnements d’Afaf Loudini, psychologue clinicienne à Casablanca Maârif, et ses références publiques.', profile),
'confidentialite.html':('Contact et confidentialité | Cabinet Afaf Loudini', 'Informations sur le cabinet Afaf Loudini, les contacts et les services externes utilisés sur le site : WhatsApp, Google Maps, Google Fonts et GitHub Pages.', privacy),
'ar.html':('أخصائية نفسية بالدار البيضاء المعاريف | Afaf Loudini', 'Afaf Loudini أخصائية نفسية في المعاريف بالدار البيضاء. استشارات للأطفال والمراهقين والبالغين والأزواج والأسرة، في العيادة أو عن بُعد، بموعد مسبق.', arabic),
'404.html':('Page introuvable | Afaf Loudini','Retrouvez le cabinet d’Afaf Loudini, psychologue clinicienne à Casablanca.',notfound)}

PAGE_UPDATED = {
    'index.html': '2026-12-16',
    'departments.html': '2026-12-16',
    'articles.html': '2026-12-16',
    'localisation.html': '2026-12-16',
    'afaf-loudini.html': '2026-12-16',
    'confidentialite.html': '2026-12-16',
    'ar.html': '2026-12-16',
}


def structured_data(filename, url, title, description):
    person_id = BASE + '/#afaf-loudini'
    cabinet_id = BASE + '/#cabinet'
    website_id = BASE + '/#website'
    language = 'ar' if filename == 'ar.html' else 'fr'
    page_type = {'localisation.html': 'ContactPage', 'afaf-loudini.html': 'ProfilePage', 'articles.html': 'CollectionPage'}.get(filename, 'WebPage')
    page = {
        '@type': page_type, '@id': url, 'url': url, 'name': title,
        'description': description, 'inLanguage': language,
        'isPartOf': {'@id': website_id},
        'about': [{'@id': person_id}, {'@id': cabinet_id}],
    }
    if filename == 'afaf-loudini.html':
        page['mainEntity'] = {'@id': person_id}
    if filename in PAGE_UPDATED:
        page['dateModified'] = PAGE_UPDATED[filename]
    graph = [
        {'@type': 'WebSite', '@id': website_id, 'url': BASE + '/', 'name': 'Afaf Loudini', 'inLanguage': ['fr', 'ar'], 'publisher': {'@id': cabinet_id}},
        {'@type': 'Person', '@id': person_id, 'name': 'Afaf Loudini',
         'jobTitle': 'Psychologue clinicienne', 'url': BASE + '/afaf-loudini.html',
         'image': BASE + '/images/afaf-portrait.webp', 'worksFor': {'@id': cabinet_id},
         'sameAs': [LINKEDIN, 'https://www.instagram.com/psy.loudiniafaf/']},
        {'@type': 'LocalBusiness', '@id': cabinet_id,
         'name': 'Cabinet Afaf Loudini — Psychologue clinicienne', 'url': BASE + '/',
         'description': 'Cabinet d’Afaf Loudini, psychologue clinicienne à Casablanca Maârif. Consultations sur rendez-vous.',
         'logo': BASE + '/images/logo_afaf_loudini.png',
         'image': [BASE + '/images/' + item[0] for item in CABINET_PHOTOS[:3]], 'areaServed': 'Casablanca',
         'telephone': '+212610098645', 'email': 'afafloudini@gmail.com',
         'address': {'@type': 'PostalAddress', 'streetAddress': '305 boulevard Bir Anzarane, Romandie 2, Tour Ryad, appartement 1', 'addressLocality': 'Casablanca', 'postalCode': '20104', 'addressCountry': 'MA'}},
        page,
    ]
    if filename == 'departments.html':
        service_ids = []
        for _, slug, name, _, detail in SERVICES:
            service_id = BASE + '/departments.html#' + slug
            graph.append({'@type': 'Service', '@id': service_id, 'url': service_id,
                          'name': name, 'description': detail, 'provider': {'@id': cabinet_id}})
            service_ids.append({'@id': service_id})
        page['mainEntity'] = service_ids
    return {'@context': 'https://schema.org', '@graph': graph}

for filename,(title,description,body) in PAGES.items():
    url=BASE+('/' if filename=='index.html' else '/'+filename)
    language = 'ar' if filename == 'ar.html' else 'fr'
    locale = 'ar_MA' if language == 'ar' else 'fr_MA'
    direction = ' dir="rtl"' if language == 'ar' else ''
    image_alt = 'Afaf Loudini خلال لقاء في SUP’RH' if language == 'ar' else 'Afaf Loudini lors d’une intervention à SUP’RH'
    social_image = BASE + '/images/afaf-conference.webp'
    if filename == 'localisation.html':
        social_image = BASE + '/images/cabinet-consultation.webp'
        image_alt = CABINET_PHOTOS[0][2]
    page_header = arabic_header() if language == 'ar' else header(filename)
    page_footer = arabic_footer() if language == 'ar' else footer()
    alternates = ''
    if filename in ('index.html', 'ar.html'):
        alternates = f'<link rel="alternate" hreflang="fr" href="{BASE}/"><link rel="alternate" hreflang="ar" href="{BASE}/ar.html"><link rel="alternate" hreflang="x-default" href="{BASE}/">'
    schema = structured_data(filename, url, title, description)
    metadata=f'<meta name="robots" content="noindex, follow">' if filename=='404.html' else f'<link rel="canonical" href="{url}">'
    html=f'''<!doctype html>
<html lang="{language}"{direction}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(title)}</title><meta name="description" content="{escape(description)}">{metadata}{alternates}
<meta name="theme-color" content="#f1f9fa"><meta property="og:type" content="website"><meta property="og:locale" content="{locale}"><meta property="og:site_name" content="Afaf Loudini"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(description)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{social_image}"><meta property="og:image:alt" content="{image_alt}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/images/logo_afaf_loudini.png" type="image/png"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&amp;family=DM+Serif+Display&amp;display=swap" rel="stylesheet"><link rel="stylesheet" href="/css/site.css"><script defer src="/js/site.js"></script>
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script></head><body>{page_header}<main id="main">{body}</main>{page_footer}</body></html>'''
    (ROOT/filename).write_text(html+'\n')
print(f'Rendered {len(PAGES)} static pages.')

# Generate the sitemap from the same route list as the pages. Dates change only
# when an editor updates PAGE_UPDATED for a significant content revision.
ET.register_namespace('', 'http://www.sitemaps.org/schemas/sitemap/0.9')
namespace = 'http://www.sitemaps.org/schemas/sitemap/0.9'
urlset = ET.Element(f'{{{namespace}}}urlset')
for filename in PAGES:
    if filename == '404.html':
        continue
    entry = ET.SubElement(urlset, f'{{{namespace}}}url')
    ET.SubElement(entry, f'{{{namespace}}}loc').text = BASE + ('/' if filename == 'index.html' else '/' + filename)
    ET.SubElement(entry, f'{{{namespace}}}lastmod').text = PAGE_UPDATED[filename]
ET.indent(urlset, space='  ')
ET.ElementTree(urlset).write(ROOT / 'sitemap.xml', encoding='UTF-8', xml_declaration=True)
