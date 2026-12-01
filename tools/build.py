#!/usr/bin/env python3
"""Génère les pages HTML statiques. Usage: python3 tools/build.py (depuis /workspace/maitre-r-site)."""
import pathlib
ROOT=pathlib.Path(__file__).resolve().parent.parent
def ph(t): return f'<mark class="ph">[{t}]</mark>'
NOM=ph("NOM"); BARREAU=ph("BARREAU"); ADR=ph("ADRESSE"); TEL=ph("TÉLÉPHONE"); MAIL=ph("E-MAIL")

NAV=[("index.html","Accueil"),("cabinet.html","Le Cabinet"),("domaines.html","Domaines d’intervention"),("honoraires.html","Honoraires"),("contact.html","Contact")]

def header(cur):
    items="".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}</a></li>' for h,t in NAV)
    return f'''<a class="skip" href="#main">Aller au contenu</a>
<header class="site-header"><div class="wrap">
<a class="brand" href="index.html" aria-label="Maître [NOM], avocat — accueil"><b>Maître {NOM}</b><small>Avocat · Droit pénal</small></a>
<button class="burger" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Navigation principale"><ul>{items}<li><a class="cta" href="contact.html#urgence">Urgence garde à vue</a></li></ul></nav>
</div></header>'''

FOOT=f'''<footer class="site-footer"><div class="wrap">
<div class="fgrid">
<div><div class="flogo">Maître {NOM}<small>Avocat · Droit pénal</small></div></div>
<div><h2>Cabinet</h2><address style="font-style:normal">{ADR}<br>{ph("CODE POSTAL")} {ph("VILLE")}<br><a href="tel:">{TEL}</a><br><a href="mailto:">{MAIL}</a></address></div>
<div><h2>Domaines d’intervention</h2><ul><li><a href="domaines.html#garde-a-vue">Garde à vue</a></li><li><a href="domaines.html#correctionnel">Tribunal correctionnel</a></li><li><a href="domaines.html#assises">Cour d’assises</a></li><li><a href="domaines.html#affaires">Droit pénal des affaires</a></li><li><a href="domaines.html#victimes">Victimes</a></li></ul></div>
<div><h2>Informations</h2><ul><li><a href="cabinet.html">Le Cabinet</a></li><li><a href="honoraires.html">Honoraires</a></li><li><a href="contact.html">Contact</a></li><li><a href="mentions-legales.html">Mentions légales</a></li></ul></div>
</div>
<div class="legal-bar"><span>Maître {NOM} — Avocat au Barreau de {BARREAU}</span><span>Médiateur de la consommation de la profession d’avocat : <a href="https://mediateur-consommation-avocat.fr" rel="noopener">mediateur-consommation-avocat.fr</a></span><span><a href="mentions-legales.html">Mentions légales &amp; données personnelles</a></span></div>
</div></footer>'''

def page(fn,title,desc,body,hero,cur=None):
    cur=cur or fn
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#000000">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:locale" content="fr_FR">
<meta name="robots" content="noindex"><!-- TODO: retirer noindex à la mise en ligne, après validation de Maître [NOM] -->
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%23000'/%3E%3Ctext x='32' y='45' font-family='serif' font-size='40' text-anchor='middle' fill='%23fff'%3EM%3C/text%3E%3C/svg%3E">
<link rel="preload" href="assets/fonts/CormorantGaramond-500.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/InterTight-300.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/fonts.css">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
{header(cur)}
<main id="main">
{hero}
{body}
</main>
{FOOT}
<script src="assets/main.js" defer></script>
</body>
</html>
'''

def subhero(label,h1):
    return f'<div class="dark hero hero-sub"><div class="wrap"><p class="label">{label}</p>{h1}</div></div>'

URG=f'''<section class="urgence" id="urgence" aria-labelledby="urg-t"><div class="wrap">
<div><p class="label">Urgence pénale</p><h2 id="urg-t">Placé(e) en garde à vue, ou un proche l’est&nbsp;?</h2></div>
<div><a class="tel" href="tel:">{TEL}</a><p style="margin:0;color:#cfcfcf">{ph("DISPONIBILITÉ : à préciser par Maître [NOM] — ex. permanence, horaires, joignabilité en dehors des heures ouvrées")}</p></div>
</div></section>'''

# ---------- ACCUEIL
home_hero=f'''<div class="dark hero"><div class="wrap">
<p class="label">Maître {NOM} · Avocat au Barreau de {BARREAU}</p>
<h1>La défense pénale, <span class="hl">avec rigueur</span> et discrétion</h1>
<p class="lead">Assistance et défense des personnes mises en cause ou victimes d’une infraction, à chaque étape de la procédure : de la garde à vue à l’exécution de la peine.</p>
<div class="btns"><a class="btn solid" href="contact.html#urgence">Urgence garde à vue</a><a class="btn" href="contact.html">Prendre contact</a></div>
</div><span class="scroll-cue" aria-hidden="true">Défiler</span></div>'''

DOM=[
("garde-a-vue","Garde à vue & auditions libres","Assistance dès le début de la mesure : entretien confidentiel, présence aux auditions et aux confrontations, vérification du respect de vos droits."),
("instruction","Instruction & mise en examen","Défense devant le juge d’instruction, contrôle judiciaire, détention provisoire et débats devant le juge des libertés et de la détention."),
("correctionnel","Tribunal correctionnel & de police","Préparation et plaidoirie à l’audience, comparution immédiate, CRPC, composition pénale, appel."),
("assises","Cour d’assises & cour criminelle départementale","Défense des personnes accusées de crimes, de l’instruction jusqu’à l’audience de jugement et à l’appel."),
("affaires","Droit pénal des affaires","Assistance des dirigeants et des entreprises : abus de biens sociaux, escroquerie, abus de confiance, fraude fiscale, probité…"),
("victimes","Assistance des victimes","Dépôt de plainte, constitution de partie civile, demande d’indemnisation (CIVI), accompagnement à l’audience."),
("mineurs","Droit pénal des mineurs","Assistance du mineur et de sa famille devant le juge des enfants, le tribunal pour enfants et les juridictions spécialisées."),
("execution","Exécution & application des peines","Aménagement de peine, libération conditionnelle, bracelet électronique, devant le juge de l’application des peines."),
("routier","Infractions routières (si retenu)","Défense en cas de délit routier : conduite sous l’empire d’un état alcoolique ou de stupéfiants, grand excès de vitesse, suspension du permis."),
]
SHORT={"garde-a-vue":"Assistance dès le début de la mesure.","instruction":"Défense devant le juge d’instruction et le JLD.","correctionnel":"Préparation et défense à l’audience.","assises":"Défense devant les juridictions criminelles.","affaires":"Assistance des dirigeants et des entreprises.","victimes":"Plainte, partie civile, indemnisation."}
cards="".join(f'<a href="domaines.html#{i}"><span class="n">{n+1:03d}</span><h3>{t}</h3><p>{SHORT[i]}</p></a>' for n,(i,t,d) in enumerate(DOM[:6]))
home_body=f'''
<section aria-labelledby="h-intro"><div class="wrap grid2">
<div><p class="label">Le Cabinet</p></div>
<div><h2 id="h-intro" class="statement" style="text-transform:none">Face à la procédure pénale, chaque dossier appelle une défense personnelle, construite avec le client.</h2>
<p style="margin-top:2rem">Maître {NOM}, avocat inscrit au Barreau de {BARREAU}, intervient en matière pénale auprès de particuliers et de dirigeants. {ph("PRÉSENTATION COURTE DU CABINET — à rédiger avec Maître [NOM] : ton, parcours, manière de travailler. Ne contenir ni promesse de résultat ni comparaison avec d’autres avocats.")}</p>
<p><a class="btn ink" href="cabinet.html">Découvrir le Cabinet</a></p></div>
</div></section>
<section class="soft" aria-labelledby="h-dom"><div class="wrap">
<p class="label">Domaines d’intervention</p><h2 id="h-dom" style="margin-bottom:3rem;max-width:18ch">Une pratique centrée sur le droit pénal</h2>
<div class="cards three">{cards}</div>
<p style="margin-top:2rem"><a class="btn ink" href="domaines.html">Tous les domaines</a></p>
</div></section>
<section aria-labelledby="h-methode"><div class="wrap grid2">
<div><p class="label">Accompagnement</p><h2 id="h-methode">Une défense en quatre temps</h2></div>
<ol class="steps">
<li><div><h3>Écoute &amp; confidentialité</h3><p>Premier échange couvert par le secret professionnel : faits, contexte, enjeux, procédure en cours.</p></div></li>
<li><div><h3>Analyse du dossier</h3><p>Étude de la procédure, des pièces et des éléments de preuve, vérification de la régularité des actes.</p></div></li>
<li><div><h3>Stratégie de défense</h3><p>Options expliquées clairement, décidées avec vous, en tenant compte de vos objectifs et des risques.</p></div></li>
<li><div><h3>Présence à chaque étape</h3><p>Auditions, interrogatoires, audiences : une assistance tout au long de la procédure.</p></div></li>
</ol></div></section>
{URG}'''
# ---------- CABINET
cab_body=f'''
<section aria-labelledby="c-1"><div class="wrap grid2">
<div><div class="portrait" role="img" aria-label="Emplacement du portrait de Maître [NOM]">{ph("PORTRAIT — photo professionnelle de Maître [NOM], noir &amp; blanc recommandé")}</div></div>
<div><p class="label">Maître {NOM}</p><h2 id="c-1" style="margin-bottom:2rem">Avocat au Barreau de {BARREAU}</h2>
<p>{ph("PARCOURS — formation universitaire, CAPA, date de prestation de serment, expériences. À fournir par Maître [NOM] ; ne rien indiquer qui ne soit exact et vérifiable.")}</p>
<p>{ph("MOT DU CABINET — quelques lignes sur la conception de la défense pénale et la relation avec le client, rédigées par Maître [NOM].")}</p>
<table class="table"><tbody>
<tr><th scope="row">Barreau</th><td>{BARREAU}</td></tr>
<tr><th scope="row">Structure d’exercice</th><td>{ph("EXERCICE INDIVIDUEL / SELARL / SELAS / AARPI …")}</td></tr>
<tr><th scope="row">Langues</th><td>{ph("LANGUES PARLÉES")}</td></tr>
<tr><th scope="row">Juridictions</th><td>{ph("RESSORT / JURIDICTIONS DE PRÉDILECTION — facultatif")}</td></tr>
</tbody></table></div>
</div></section>
<section class="soft" aria-labelledby="c-2"><div class="wrap">
<p class="label">Déontologie</p><h2 id="c-2" style="margin-bottom:3rem;max-width:20ch">Les principes qui encadrent la défense</h2>
<div class="cards">
<div><span class="n">001</span><h3>Secret professionnel</h3><p>Vos échanges avec votre avocat sont confidentiels, sans limite de temps.</p></div>
<div><span class="n">002</span><h3>Indépendance</h3><p>L’avocat défend librement les intérêts de son client, dans le respect de la loi.</p></div>
<div><span class="n">003</span><h3>Dignité &amp; probité</h3><p>Une exigence de loyauté envers le client, la justice et la partie adverse.</p></div>
<div><span class="n">004</span><h3>Humanité</h3><p>Une écoute attentive des personnes confrontées à l’épreuve d’une procédure pénale.</p></div>
</div></div></section>
<section aria-labelledby="c-3"><div class="wrap grid2"><div><p class="label">Contact</p></div>
<div><h2 id="c-3" class="statement" style="text-transform:none">Une question sur votre situation&nbsp;?</h2><p style="margin-top:1.5rem">Un premier échange permet de faire le point sur la procédure et d’envisager les suites.</p><p><a class="btn ink" href="contact.html">Contacter le cabinet</a></p></div></div></section>
{URG}'''
# ---------- DOMAINES
items="".join(f'<li id="{i}"><span class="n">{n+1:03d}</span><h3>{t}</h3><p>{d}</p></li>' for n,(i,t,d) in enumerate(DOM))
dom_body=f'''
<section aria-labelledby="d-1"><div class="wrap">
<div class="grid2" style="margin-bottom:4rem"><div><p class="label">Matières traitées</p></div>
<div><h2 id="d-1" class="statement" style="text-transform:none">Du premier interrogatoire à l’exécution de la peine, une assistance adaptée à chaque phase de la procédure pénale.</h2>
<p style="margin-top:1.5rem" class="notice">{ph("À VALIDER — La liste ci-dessous décrit les matières dans lesquelles Maître [NOM] intervient effectivement. Retirer toute ligne qui ne relève pas de sa pratique réelle (RIN art. 10.2 : information sincère).")}</p></div></div>
<ul class="domains">{items}</ul>
</div></section>
<section class="soft" aria-labelledby="d-faq"><div class="wrap grid2">
<div><p class="label">Informations générales</p><h2 id="d-faq">Garde à vue : l’essentiel</h2></div>
<div>
<details><summary>Ai-je droit à un avocat ?</summary><p>Oui. Toute personne placée en garde à vue peut demander à être assistée par un avocat dès le début de la mesure, qu’elle l’ait choisi ou qu’il soit désigné d’office.</p></details>
<details><summary>Que peut faire l’avocat pendant la garde à vue ?</summary><p>Il s’entretient confidentiellement avec la personne gardée à vue, consulte certains documents de la procédure et assiste aux auditions et confrontations.</p></details>
<details><summary>Dois-je répondre aux questions&nbsp;?</summary><p>La personne gardée à vue est informée de son droit de faire des déclarations, de répondre aux questions ou de se taire. Il est recommandé d’en parler avec un avocat avant toute audition.</p></details>
<details><summary>Combien de temps dure une garde à vue&nbsp;?</summary><p>En principe 24 heures, prolongeable dans certains cas, avec des durées plus longues pour certaines infractions. {ph("VÉRIFIER / COMPLÉTER par Maître [NOM]")}</p></details>
<p style="margin-top:1.5rem;font-size:.9rem;color:#444">Ces informations sont d’ordre général et ne constituent pas une consultation juridique. Chaque situation est particulière : contactez le cabinet.</p>
</div></div></section>
{URG}'''
# ---------- HONORAIRES
hon_body=f'''
<section aria-labelledby="o-1"><div class="wrap grid2">
<div><p class="label">Transparence</p><h2 id="o-1">Honoraires</h2></div>
<div class="prose">
<p class="statement" style="text-transform:none">Les honoraires sont fixés d’un commun accord, en toute transparence, dans le cadre d’une convention écrite.</p>
<h2>Convention d’honoraires</h2>
<p>Avant toute intervention, sauf urgence, une convention d’honoraires est établie. Elle précise la mission confiée, le mode de détermination des honoraires, les frais et débours éventuels, ainsi que les modalités de règlement. À défaut de convention, les honoraires sont fixés selon les usages, la situation de fortune du client, la difficulté de l’affaire, les frais exposés par l’avocat, sa notoriété et les diligences accomplies.</p>
<h2>Modalités</h2>
<ul><li>{ph("MODE DE FACTURATION : forfait par phase / taux horaire / autre — à préciser par Maître [NOM]")}</li>
<li>{ph("PREMIER RENDEZ-VOUS : gratuit ou payant, tarif indicatif — à préciser")}</li>
<li>Les honoraires sont indiqués hors taxes ou toutes taxes comprises avec la TVA au taux en vigueur {ph("À CONFIRMER selon le régime fiscal")}.</li></ul>
<h2>Aide juridictionnelle &amp; protection juridique</h2>
<p>Sous conditions de ressources, l’aide juridictionnelle permet une prise en charge totale ou partielle des frais de défense. Votre contrat d’assurance (protection juridique) peut également couvrir tout ou partie des honoraires. {ph("PRÉCISER si le cabinet accepte les missions au titre de l’aide juridictionnelle et de la commission d’office / permanence pénale")}</p>
<h2>Contestation &amp; médiation</h2>
<p>En cas de difficulté sur les honoraires, vous pouvez adresser une réclamation écrite à l’avocat. À défaut de solution, vous pouvez saisir le Bâtonnier de l’Ordre des avocats du Barreau de {BARREAU}, ou le médiateur de la consommation de la profession d’avocat :</p>
<p><strong>Médiateur de la consommation de la profession d’avocat</strong><br>180 boulevard Haussmann, 75008 Paris<br><a href="mailto:mediateur-conso@mediateur-consommation-avocat.fr">mediateur-conso@mediateur-consommation-avocat.fr</a><br><a href="https://mediateur-consommation-avocat.fr" rel="noopener">https://mediateur-consommation-avocat.fr</a></p>
<p class="notice">Coordonnées du médiateur à re-vérifier avant publication (désignation du CNB, janvier 2026). La saisine du Bâtonnier rend irrecevable celle du médiateur ; la convention d’honoraires doit reprendre ces mentions.</p>
</div></div></section>
{URG}'''
# ---------- CONTACT
con_body=f'''
<section aria-labelledby="k-1"><div class="wrap grid2">
<div><p class="label">Coordonnées</p><h2 id="k-1" style="margin-bottom:2rem">Cabinet de Maître {NOM}</h2>
<address style="font-style:normal;line-height:1.9">{ADR}<br>{ph("CODE POSTAL")} {ph("VILLE")}<br><br>Téléphone : <a href="tel:">{TEL}</a><br>E-mail : <a href="mailto:">{MAIL}</a><br><br>Horaires : {ph("HORAIRES D’ACCUEIL")}<br>Accès : {ph("TRANSPORTS / PARKING / ACCESSIBILITÉ PMR")}</address>
<p style="margin-top:2rem" class="notice">Par respect du secret professionnel et de la confidentialité, évitez de détailler votre affaire par ce formulaire. Un échange téléphonique ou un rendez-vous sera plus adapté.</p></div>
<div><p class="label">Écrire au cabinet</p>
<form id="contact-form" method="post" action="#" novalidate>
<!-- TODO: action = point de traitement du formulaire (hébergé UE, conforme RGPD) -->
<div><label for="f-nom">Nom et prénom *</label><input id="f-nom" name="nom" autocomplete="name" required></div>
<div><label for="f-tel">Téléphone *</label><input id="f-tel" name="tel" type="tel" autocomplete="tel" required></div>
<div><label for="f-mail">E-mail</label><input id="f-mail" name="email" type="email" autocomplete="email"></div>
<div><label for="f-obj">Votre demande concerne</label><select id="f-obj" name="objet"><option>Une garde à vue en cours</option><option>Une convocation (police, justice)</option><option>Une procédure devant un tribunal</option><option>Je suis victime</option><option>Autre</option></select></div>
<div><label for="f-msg">Message (informations succinctes) *</label><textarea id="f-msg" name="message" required></textarea></div>
<p class="hp"><label for="f-hp">Ne pas remplir</label><input id="f-hp" name="website" tabindex="-1" autocomplete="off"></p>
<div class="check"><input type="checkbox" id="f-rgpd" name="rgpd" required><label for="f-rgpd">J’accepte que mes données soient utilisées pour répondre à ma demande, conformément à la <a href="mentions-legales.html#donnees">politique de confidentialité</a>. *</label></div>
<div><button class="btn ink" type="submit">Envoyer</button></div>
<div id="form-msg" class="form-msg" role="status" tabindex="-1">Version de démonstration : le formulaire n’est pas encore relié à un service d’envoi.</div>
</form></div>
</div></section>
{URG}'''
# ---------- MENTIONS
men_body=f'''
<section><div class="wrap"><div class="prose">
<p class="notice">Page à compléter et faire valider par Maître {NOM} (et, si besoin, par son Ordre) avant toute mise en ligne.</p>
<h2>Éditeur du site</h2>
<p>Maître {NOM}, avocat inscrit au Barreau de {BARREAU}.<br>Structure d’exercice : {ph("EXERCICE INDIVIDUEL / SELARL / SELAS …")}<br>Adresse professionnelle : {ADR}, {ph("CODE POSTAL")} {ph("VILLE")}<br>Téléphone : {TEL} — E-mail : {MAIL}<br>SIRET : {ph("SIRET")} — N° TVA intracommunautaire : {ph("N° TVA")}<br>Directeur de la publication : Maître {NOM}</p>
<h2>Titre professionnel &amp; règles déontologiques</h2>
<p>Titre professionnel : avocat, délivré en France. Autorité de contrôle : Ordre des avocats du Barreau de {BARREAU} — {ph("ADRESSE DE L’ORDRE")} — {ph("SITE DE L’ORDRE")}.</p>
<p>Règles applicables : loi n° 71-1130 du 31 décembre 1971 ; décret n° 91-1197 du 27 novembre 1991 ; décret n° 2005-790 du 12 juillet 2005 relatif aux règles de déontologie ; Règlement intérieur national (RIN) de la profession d’avocat, consultables sur <a href="https://www.cnb.avocat.fr" rel="noopener">cnb.avocat.fr</a>.</p>
<h2>Assurance &amp; garanties</h2>
<p>Responsabilité civile professionnelle : {ph("ASSUREUR, N° DE CONTRAT, ADRESSE")}. Garantie financière / maniement de fonds : {ph("CAISSE DES RÈGLEMENTS PÉCUNIAIRES DES AVOCATS (CARPA) DE …")}.</p>
<h2>Médiation de la consommation</h2>
<p>Conformément aux articles L.612-1 et R.616-1 du Code de la consommation, le client peut recourir gratuitement au médiateur de la consommation de la profession d’avocat, après réclamation écrite préalable à l’avocat : Médiateur de la consommation de la profession d’avocat, 180 boulevard Haussmann, 75008 Paris — <a href="https://mediateur-consommation-avocat.fr" rel="noopener">https://mediateur-consommation-avocat.fr</a> — mediateur-conso@mediateur-consommation-avocat.fr. La saisine du Bâtonnier est également possible (voir page <a href="honoraires.html">Honoraires</a>).</p>
<h2>Hébergement</h2>
<p>{ph("HÉBERGEUR : raison sociale, adresse, téléphone")}</p>
<h2>Conception du site</h2>
<p>{ph("AGENCE / PRESTATAIRE")}</p>
<h2>Propriété intellectuelle</h2>
<p>Les contenus de ce site (textes, graphismes, logo, photographies) sont protégés par le droit d’auteur. Toute reproduction sans autorisation est interdite. {ph("Mentionner les crédits photo / droits d’image")}</p>
<h2>Responsabilité</h2>
<p>Les informations diffusées ont une portée générale et ne constituent pas une consultation juridique. Elles ne sauraient remplacer l’avis personnalisé d’un avocat. Les liens hypertextes éventuels vers des sites tiers n’engagent pas la responsabilité de l’éditeur.</p>
<h2 id="donnees">Données personnelles</h2>
<p>Responsable de traitement : Maître {NOM}. Les données saisies dans le formulaire de contact (identité, coordonnées, message) sont traitées pour répondre à votre demande (base légale : mesures précontractuelles / intérêt légitime), et conservées {ph("DURÉE, ex. 12 mois")} puis supprimées, sauf ouverture d’un dossier. Elles sont couvertes par le secret professionnel et ne sont pas transmises à des tiers, hors prestataires techniques {ph("préciser : hébergeur, messagerie")}.</p>
<p>Vous disposez d’un droit d’accès, de rectification, d’effacement, d’opposition et de limitation, à exercer à {MAIL}. Vous pouvez introduire une réclamation auprès de la CNIL (<a href="https://www.cnil.fr" rel="noopener">cnil.fr</a>).</p>
<p>Ce site n’utilise ni cookie de mesure d’audience ni traceur publicitaire {ph("À RE-VÉRIFIER si une solution d’analyse, une carte ou une vidéo tierce est ajoutée : bandeau de consentement requis")}.</p>
</div></div></section>'''

PAGES=[
("index.html","Maître [NOM] — Avocat en droit pénal · Barreau de [BARREAU]","Maître [NOM], avocat au Barreau de [BARREAU] : assistance et défense en droit pénal — garde à vue, tribunal correctionnel, cour d’assises, droit pénal des affaires, victimes.",home_body,home_hero),
("cabinet.html","Le Cabinet — Maître [NOM], avocat au Barreau de [BARREAU]","Présentation du cabinet de Maître [NOM], avocat en droit pénal : parcours, principes déontologiques, informations pratiques.",cab_body,subhero("Le Cabinet",'<h1>Une défense <span class="hl">personnelle</span> et engagée</h1>')),
("domaines.html","Domaines d’intervention — Droit pénal · Maître [NOM]","Garde à vue, instruction, tribunal correctionnel, cour d’assises, droit pénal des affaires, victimes, mineurs, exécution des peines : domaines d’intervention du cabinet.",dom_body,subhero("Domaines d’intervention",'<h1>Droit pénal : <span class="hl">toutes les étapes</span> de la procédure</h1>')),
("honoraires.html","Honoraires — Maître [NOM], avocat","Principes de fixation des honoraires, convention d’honoraires, aide juridictionnelle, protection juridique et médiation de la consommation.",hon_body,subhero("Honoraires",'<h1>Des honoraires <span class="hl">convenus</span> par écrit</h1>')),
("contact.html","Contact & urgence garde à vue — Maître [NOM]","Contacter le cabinet de Maître [NOM], avocat en droit pénal : coordonnées, formulaire et urgence garde à vue.",con_body,subhero("Contact",'<h1>Parlons de <span class="hl">votre situation</span></h1>')),
("mentions-legales.html","Mentions légales — Maître [NOM], avocat","Mentions légales, informations professionnelles, médiation de la consommation et données personnelles.",men_body,subhero("Informations légales",'<h1>Mentions <span class="hl">légales</span></h1>')),
]
for fn,t,d,b,h in PAGES:
    (ROOT/fn).write_text(page(fn,t,d,b,h,cur=("honoraires.html" if fn=="honoraires.html" else fn)),encoding="utf-8")
print("ok",len(PAGES))
