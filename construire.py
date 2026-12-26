#!/usr/bin/env python3
"""Construit le site dans site/ : python3 construire.py [dossier d'emulationstation-re]

Avec le dossier d'emulationstation-re, met aussi à jour donnees/ (consoles, émulateurs et jeux en ligne)."""
import html
import json
import re
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import markdown

ICI = Path(__file__).parent
SITE = ICI / "site"
ADRESSE = "https://es-re.es-versus.workers.dev"
PLAN = json.loads((ICI / "contenu/fr/plan.json").read_text())
PAGES = [dict(page, partie=partie["nom"]) for partie in PLAN["parties"] for page in partie["pages"]]
NOTES = {"note": "cat", "attention": "robot"}


def donnees(source):
    """Relève les consoles et les jeux en ligne dans le code d'ES-RE, et les émulateurs dans son catalogue."""
    import urllib.request

    adresse = "https://raw.githubusercontent.com/JyuHo/es-re-catalog/HEAD/catalog.json"
    catalogue = json.load(urllib.request.urlopen(adresse, timeout=30))
    coeurs = {c["id"]: c["name"] for c in catalogue["cores"]["items"]}

    def nom(coeur):
        return coeur.get("name").replace("-", "_")

    consoles = [
        {
            "nom": s.findtext("fullname"),
            "dossier": s.findtext("name"),
            "fichiers": sorted({e.lower() for e in s.findtext("extension").split()}),
            "coeurs": [coeurs[nom(c)] for c in s.iter("core") if nom(c) in coeurs],
            "autres": [e["name"] for e in catalogue["standalone"] if s.findtext("name") in e["systems"]],
        }
        for s in ET.parse(source / "config/es_systems.cfg").getroot().findall("system")
    ]
    emulateurs = [{"nom": e["name"], "consoles": e["systems"]} for e in catalogue["standalone"]]
    jeux = []
    for fichier in sorted((source / "resources/versus").glob("*.json")):
        jeu = json.loads(fichier.read_text())
        jeux.append({"nom": jeu["name"], "coop": jeu.get("mode") == "coop", "genre": jeu["genre"], "coeur": jeu["core"], "console": jeu["system"]})
    valeurs = {"consoles": consoles, "emulateurs": emulateurs, "jeux": jeux}
    (ICI / "donnees.json").write_text(json.dumps(valeurs, ensure_ascii=False, indent=1) + "\n")


def tableau(titres, lignes):
    rangs = "\n".join("| " + " | ".join(ligne) + " |" for ligne in lignes)
    return f"| {' | '.join(titres)} |\n|{' --- |' * len(titres)}\n{rangs}\n"


def tableaux():
    """Les tableaux que les pages demandent avec [[nom]]"""
    d = json.loads((ICI / "donnees.json").read_text())
    noms = PLAN["consoles"]
    connues = {c["dossier"] for c in d["consoles"]}
    genres = {"fight": "Combat", "race": "Course", "action": "Action"}
    coeurs = {"fbneo": "FinalBurn Neo", "flycast": "Flycast", "snes9x": "Snes9x", "genesis_plus_gx": "Genesis Plus GX"}
    machines = {"arcade": "Arcade", "naomi": "NAOMI", "snes": "Super Nintendo", "megadrive": "Mega Drive"}
    autres = [e for e in d["emulateurs"] if set(e["consoles"]) - connues]
    return {
        "systemes": tableau(
            ["Console", "Dossier", "Fichiers", "Cœurs RetroArch", "Autres émulateurs"],
            [[c["nom"], f"`{c['dossier']}`", " ".join(f"`{e}`" for e in c["fichiers"]), ", ".join(c["coeurs"]) or "–", ", ".join(c["autres"]) or "–"] for c in d["consoles"]],
        ),
        "autres": tableau(
            ["Consoles", "Dossiers", "Émulateur"],
            [[", ".join(noms[c] for c in e["consoles"] if c not in connues), " ".join(f"`{c}`" for c in e["consoles"] if c not in connues), e["nom"]] for e in autres],
        ),
        "catalogue": tableau(
            ["Émulateur", "Consoles"],
            [[f"**{e['nom']}**", ", ".join(noms[c] for c in e["consoles"]) or "Toutes celles de ses cœurs"] for e in d["emulateurs"]],
        ),
        "versus": tableau(
            ["Jeu", "Mode", "Type", "Machine", "Émulateur"],
            [
                [j["nom"], "Co-op" if j["coop"] else "Versus", genres[j["genre"]], machines[j["console"]], coeurs[j["coeur"]]]
                for j in sorted(d["jeux"], key=lambda j: (j["coop"], j["genre"], j["nom"]))
            ],
        ),
    }


def preparer(texte, remplacements, slugs):
    for nom, valeur in remplacements.items():
        texte = texte.replace(f"[[{nom}]]", valeur)
    texte = re.sub(r"\]\(([a-z-]+)\)", lambda m: f"](/{m[1]}/)" if m[1] in slugs else erreur(f"lien inconnu : {m[1]}"), texte)
    texte = texte.replace("[[onglets]]", '<div class="onglets" markdown="1">').replace("[[/onglets]]", "</div>")
    if "[[" in texte:
        erreur("bloc inconnu : " + texte[texte.index("[[") :][:30])
    return texte


def erreur(texte):
    raise SystemExit(texte)


def image(m):
    alt, fichier, legende = m[1], m[2], m[3]
    chemin = ICI / "images" / fichier
    if not chemin.exists():
        erreur(f"image absente : {fichier}")
    largeur, hauteur = taille(chemin)
    return (
        f'<figure><img class="coupe" src="/images/{fichier}" alt="{alt}" width="{largeur}" height="{hauteur}" loading="lazy">'
        f"<figcaption>{legende}</figcaption></figure>"
    )


def taille(chemin):
    """Les dimensions d'une image WebP sans transparence"""
    octets = chemin.read_bytes()[:40]
    if octets[12:16] != b"VP8 ":
        erreur(f"{chemin.name} : enregistrez l'image en WebP avec perte")
    return int.from_bytes(octets[26:28], "little") & 0x3FFF, int.from_bytes(octets[28:30], "little") & 0x3FFF


def note(m):
    sorte = m[1]
    return f'<div class="note coupe {sorte}"><img src="/images/{NOTES[sorte]}.png" alt="" width="44" height="44"><div>'


def corps(texte):
    texte = re.sub(r'!\[([^\]]*)\]\(([\w.-]+) "([^"]*)"\)', image, texte)
    convertisseur = markdown.Markdown(
        extensions=["tables", "fenced_code", "admonition", "md_in_html", "toc"],
        extension_configs={"toc": {"toc_depth": "2"}},
    )
    page = convertisseur.convert(texte)
    page = re.sub(r'<div class="admonition (\w+)">\s*<p class="admonition-title">.*?</p>', note, page)
    page = re.sub(r'(<div class="note .*?)</div>', r"\1</div></div>", page, flags=re.S)
    page = page.replace("<table>", '<div class="defile"><table>').replace("</table>", "</table></div>")
    # le premier paragraphe présente la page
    return page.replace("<p>", '<p class="chapeau">', 1), convertisseur.toc_tokens


def sommaire(actuelle):
    parties = []
    for partie in PLAN["parties"]:
        liens = "".join(
            f'<a href="/{p["page"]}/"{" aria-current=page" if p["page"] == actuelle else ""}>{p["titre"]}</a>' for p in partie["pages"]
        )
        ouverte = " open" if any(p["page"] == actuelle for p in partie["pages"]) else ""
        parties.append(f"<details{ouverte}><summary>{partie['nom']}</summary>{liens}</details>")
    return "".join(parties)


def suite(rang):
    liens = []
    for sens, autre in (("Précédent", rang - 1), ("Suivant", rang + 1)):
        if 0 <= autre < len(PAGES):
            page = PAGES[autre]
            liens.append(f'<a class="coupe" href="/{page["page"]}/"><small>{sens}</small>{page["titre"]}</a>')
        else:
            liens.append("<span></span>")
    return "".join(liens)


def ecrire(chemin, modele, **valeurs):
    texte = (ICI / "theme" / modele).read_text()
    for nom, valeur in valeurs.items():
        texte = texte.replace("{{" + nom + "}}", valeur)
    if "{{" in texte:
        erreur(f"{modele} : valeur absente")
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(texte)


def construire():
    shutil.rmtree(SITE, ignore_errors=True)
    shutil.copytree(ICI / "images", SITE / "images")
    for fichier in ("style.css", "wiki.js", "titre.ttf", "texte.woff2", "code.woff2", "_headers"):
        shutil.copy(ICI / "theme" / fichier, SITE)
    entete = (ICI / "theme/entete.html").read_text()
    pied = (ICI / "theme/pied.html").read_text()
    remplacements, slugs, recherche = tableaux(), {p["page"] for p in PAGES}, []
    for rang, page in enumerate(PAGES):
        texte = (ICI / f"contenu/fr/{page['page']}.md").read_text()
        contenu, plan = corps(preparer(texte, remplacements, slugs))
        brut = html.unescape(re.sub(r"<[^>]+>", " ", contenu))
        description = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", contenu[: contenu.index("</p>")]))).strip()
        recherche.append({"p": page["page"], "t": page["titre"], "s": page["partie"], "x": re.sub(r"\s+", " ", brut).strip()})
        liens = "".join(f'<a href="#{t["id"]}">{t["name"]}</a>' for t in plan)
        ecrire(
            SITE / page["page"] / "index.html",
            "page.html",
            entete=entete.replace("{{adresse}}", f"{ADRESSE}/{page['page']}/").replace("{{titre}}", page["titre"] + " · Wiki ES-RE").replace("{{description}}", html.escape(description)),
            pied=pied,
            sommaire=sommaire(page["page"]),
            partie=page["partie"],
            titre=page["titre"],
            contenu=contenu,
            plan=f"<b>Sur cette page</b>{liens}" if liens else "",
            suite=suite(rang),
            source=f"https://github.com/JyuHo/es-re-wiki/edit/main/contenu/fr/{page['page']}.md",
        )
    vue = {
        "titre": "Wiki ES-RE : tout pour jouer avec EmulationStation-RE",
        "description": "Le guide d'EmulationStation-RE en français : installation, manettes, émulateurs, options et parties en ligne.",
    }
    for modele, nom, adresse in (("accueil.html", "index.html", "/"), ("404.html", "404.html", "/404")):
        haut = entete.replace("{{adresse}}", ADRESSE + adresse)
        for cle, valeur in vue.items():
            haut = haut.replace("{{" + cle + "}}", valeur)
        ecrire(SITE / nom, modele, entete=haut, pied=pied)
    (SITE / "recherche.json").write_text(json.dumps(recherche, ensure_ascii=False, separators=(",", ":")))
    adresses = "".join(f"<url><loc>{ADRESSE}/{p}</loc></url>" for p in [""] + [f"{p['page']}/" for p in PAGES])
    (SITE / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{adresses}</urlset>')
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {ADRESSE}/sitemap.xml\n")
    print(f"{len(PAGES)} pages dans {SITE}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        donnees(Path(sys.argv[1]))
    construire()
