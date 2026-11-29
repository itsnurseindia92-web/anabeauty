# Site AnaBeauty

## Modifier le site
1. Infos, prix, avis → `site_data.py`
2. Articles de blog → `content/blog_fr.py` et `content/blog_ar.py`
3. Régénérer : `python3 build.py` → tout le site est recréé dans `public/`

## Ajouter vos fichiers (puis relancer `python3 build.py`)
| Fichier | Emplacement |
|---|---|
| Logo | `assets/img/logo.png` |
| Vidéo d'accès / localisation | `assets/video/localisation.mp4` |
| Vidéo en fond de la page d'accueil (optionnel) | `assets/video/hero.mp4` |
| Autres vidéos (galerie) | `assets/video/*.mp4` |
| Photos de vos réalisations | `assets/img/galerie/` |
| Captures d'écran d'avis clientes | `assets/img/avis/` |

## Mettre en ligne
Envoyez le **contenu** du dossier `public/` chez votre hébergeur (Netlify, Hostinger…).
Ensuite : Google Search Console → ajoutez le site → envoyez `sitemap.xml`.
