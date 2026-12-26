# Wiki ES-RE

Le guide en français d'[EmulationStation-RE](https://github.com/JyuHo/emulationstation-re) : **<https://es-re.es-versus.workers.dev>**

## Corriger une page

Chaque page du site a un lien « Corriger cette page sur GitHub ». Les textes sont dans [`contenu/fr`](contenu/fr), en Markdown.

| Pour | Écrire |
| --- | --- |
| Un lien vers une autre page | `[texte](nom-de-la-page)` |
| Une image du dossier `images` (WebP) | `![description](image.webp "légende")` |
| Un conseil, un avertissement | `!!! note` ou `!!! attention`, puis le texte décalé de 4 espaces |
| Un bouton de la manette | `<kbd>Start</kbd>` |

Une nouvelle page s'ajoute aussi dans [`contenu/fr/plan.json`](contenu/fr/plan.json), qui donne l'ordre du sommaire.

## Construire le site

```sh
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python construire.py
python3 -m http.server -d site 8000
```

La construction s'arrête si un lien vers une page ou une image n'existe pas. Avec le dossier d'emulationstation-re en plus, `construire.py ../emulationstation-re` met à jour `donnees.json` : les consoles, les émulateurs du catalogue et les jeux d'ES-ONLINE.

## Mettre en ligne

Le site est sur Cloudflare. Après la construction :

```sh
npx wrangler deploy
```

## Licences

Les textes et le code sont sous [licence MIT](LICENSE). Les polices ont la leur : Chakra Petch sous [SIL OFL 1.1](theme/licence-titre.txt), Ubuntu Sans et Ubuntu Sans Mono sous [Ubuntu Font Licence](https://ubuntu.com/legal/font-licence). Les noms et les logos des jeux et des consoles appartiennent à leurs propriétaires.
