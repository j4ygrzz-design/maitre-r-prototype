# Site Maître [NOM] — première version (statique)

Pages : index, cabinet, domaines, honoraires, contact, mentions-legales (HTML/CSS, JS minimal, polices auto-hébergées, aucun traceur).
Régénérer les pages : `python3 tools/build.py` (le contenu est dans ce script). Captures : `python3 tools/screenshots.py`.
Les `[PLACEHOLDERS]` sont surlignés en jaune dans le rendu : tous à remplacer avant publication.
À la mise en ligne : retirer `<meta name="robots" content="noindex">`, brancher le formulaire (assets/main.js + action du <form>).
Inspiration : https://www.daempartners.com (ambiance noir & blanc, architecture, serif capitales + sans-serif, mot-clé en encadré inversé, libellés « / », listes numérotées 001, pied de page détaillé). Aucun texte, logo ni image copié.

## Aperçu en ligne (prototype)

Publié sur GitHub Pages (dépôt public `j4ygrzz-design/maitre-r-prototype`), avec `noindex` et `robots.txt` en Disallow.

URL : https://j4ygrzz-design.github.io/maitre-r-prototype/

### Redéployer

Depuis `/workspace/maitre-r-site` (après `python3 tools/build.py` si le contenu a changé) :

```bash
git add -A
git status
git commit -m "Update prototype"
git push origin main
```

GitHub Pages se met à jour en une à deux minutes. Vérifier : `curl -sI https://j4ygrzz-design.github.io/maitre-r-prototype/`
