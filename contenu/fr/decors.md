Habillez les côtés de l'écran avec un cadre, et retrouvez l'image d'une vieille télé.

## Les décorations

Un jeu en 4:3 laisse deux bandes noires sur un écran large. Une décoration les remplace par un cadre aux couleurs de la console ou du jeu.

**Pack de décorations**, dans la configuration avancée d'un jeu ou d'une console, propose :

- **Auto** : le premier pack qui a une image pour le jeu, sinon pour la console ;
- **Aucun** : pas de cadre ;
- **un pack précis**.

Elles marchent avec RetroArch, et aussi avec PCSX2, Dolphin et DuckStation.

## The Bezel Project

**Menu principal > Mises à jour & téléchargements > Le Bezel Project** télécharge, console par console, les cadres des jeux que vous avez.

## Ajouter les vôtres

Copiez votre pack dans son propre dossier :

```
~/.local/share/emulationstation/decorations/<mon-pack>/
```

ES-RE cherche une image `.png` dans cet ordre :

1. pour le jeu : `games/<système>/<jeu>.png` ;
2. pour la console : `systems/<système>.png` ;
3. pour tout le reste : `default.png`.

## Les shaders

Un shader transforme l'image : lignes d'un écran cathodique, couleurs, contours.

| Émulateur | Réglage |
| --- | --- |
| **RetroArch** | Un préréglage `.slangp` ou `.glslp` du dossier des shaders |
| **PCSX2** | Lignes, filtres et écran cathodique intégrés |
| **Dolphin** | Lignes, écran cathodique, ou un shader de votre choix |

ES-RE ne montre un réglage que si l'émulateur sait l'appliquer.
