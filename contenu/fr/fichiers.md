ES-RE range ses fichiers dans les dossiers habituels de Linux. Voici où trouver chacun.

| Quoi | Dossier |
| --- | --- |
| Vos jeux | `~/ROMs/<système>` |
| Réglages et manettes | `~/.config/emulationstation` |
| BIOS | `~/.local/share/emulationstation/bios` |
| Sauvegardes et états | `~/.local/share/emulationstation/saves` |
| Captures d'écran | `~/.local/share/emulationstation/screenshots` |
| Thèmes | `~/.local/share/emulationstation/themes` |
| Décorations | `~/.local/share/emulationstation/decorations` |
| Shaders | `~/.local/share/emulationstation/shaders` |
| Téléchargements en cours, vignettes | `~/.cache/emulationstation` |
| Journal | `~/.local/state/emulationstation/es_log.txt` |

Les dossiers qui commencent par un point sont cachés : <kbd>Ctrl</kbd> + <kbd>H</kbd> les affiche dans la plupart des gestionnaires de fichiers.

## Sauvegarder son installation

Copiez ces trois dossiers pour tout garder :

1. `~/ROMs`
2. `~/.config/emulationstation`
3. `~/.local/share/emulationstation`

Le dossier `~/.cache/emulationstation` peut être supprimé sans risque : ES-RE le recrée.

!!! note
    L'ancien dossier `~/.emulationstation` n'est plus lu. Déplacez vos réglages dans `~/.config/emulationstation`, et vos thèmes et collections dans `~/.local/share/emulationstation`.
