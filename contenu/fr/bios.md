Certaines consoles ont besoin de leur logiciel interne, le BIOS, pour démarrer. ES-RE n'en fournit aucun.

## Où les mettre

Tous les BIOS vont dans un seul dossier :

```
~/.local/share/emulationstation/bios
```

ES-RE l'indique aux émulateurs. Respectez exactement le nom des fichiers, majuscules comprises.

## Les plus courants

| Console | Fichiers | Nécessaire ? |
| --- | --- | --- |
| PlayStation | `scph5500.bin` (Japon), `scph5501.bin` (États-Unis), `scph5502.bin` (Europe) | Oui |
| Mega-CD | `bios_CD_J.bin`, `bios_CD_U.bin`, `bios_CD_E.bin` | Oui |
| PC Engine CD | `syscard3.pce` | Oui |
| Famicom Disk System | `disksys.rom` | Oui |
| Game Boy Advance | `gba_bios.bin` | Non |
| Arcade Neo Geo | `neogeo.zip`, dans le dossier des jeux | Oui |

Chaque émulateur a ses propres besoins. En cas de doute, la [documentation des cœurs RetroArch](https://docs.libretro.com/) donne la liste exacte.

## Vérifier ses BIOS

Selon votre installation, **Menu principal > Paramètres des jeux** contient deux outils :

- **Vérifier les BIOS manquants** montre ce qui manque pour vos consoles.
- **Vérifier les BIOS avant de lancer un jeu** vous prévient au bon moment.

Si vous utilisez [RomM](romm), ES-RE peut aussi récupérer les BIOS depuis votre serveur.
