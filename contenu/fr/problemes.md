Les pannes les plus courantes, leur cause et leur solution.

## ES-RE ne démarre pas

- **Aucun jeu trouvé** : une console n'existe que si son dossier contient un jeu. [Ajoutez-en un](jeux) dans `~/ROMs/<système>`.
- **Une erreur au lancement** : ouvrez un terminal et tapez `emulationstation --debug`. Le détail est dans `~/.local/state/emulationstation/es_log.txt`.
- **Plein écran impossible** : essayez `emulationstation --windowed --resolution 1280 720`.

## Une console n'apparaît pas

Vérifiez le nom de son dossier et l'extension des fichiers dans [Systèmes compatibles](systemes), puis redémarrez ES-RE.

## Un jeu se ferme aussitôt

1. L'émulateur ou le cœur est-il installé ? Voyez le [catalogue](catalogue).
2. La console a-t-elle besoin d'un [BIOS](bios) ?
3. Pour l'arcade, l'archive correspond-elle à [votre émulateur](arcade) ?

## La manette ne répond plus

Suivez la fin de la page [Configurer une manette](manette).

## Le centre de contrôle ne s'ouvre pas

Il a besoin de la fenêtre d'ES-RE pendant le jeu. Dans les options développeur, désactivez **Cacher EmulationStation au lancement d'un jeu**.

## Le cadre cache une partie de l'image

La plupart des cadres sont dessinés pour des jeux en 4:3. Choisissez un autre [pack de décorations](decors), ou *Aucun*, pour cette console.

## Demander de l'aide

[Signalez le problème sur GitHub](https://github.com/JyuHo/emulationstation-re/issues) avec :

- votre version d'ES-RE, visible en bas du menu principal ;
- votre système et votre matériel ;
- ce que vous faisiez, et ce qui s'est passé ;
- le fichier `es_log.txt`.

!!! attention
    Relisez le journal avant de l'envoyer : il contient les noms de vos dossiers et de vos jeux.
