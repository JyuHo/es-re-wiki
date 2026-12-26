Chaque console a son dossier. Déposez-y vos jeux, mettez la liste à jour, et ils apparaissent.

## Où mettre les jeux

Au premier démarrage, ES-RE crée le dossier `~/ROMs`. Rangez les jeux dans le sous-dossier de leur console :

```
~/ROMs/
  snes/        jeux Super Nintendo
  megadrive/   jeux Mega Drive
  psx/         jeux PlayStation
  arcade/      jeux d'arcade
```

Le nom du dossier de chaque console, et les fichiers qu'elle accepte, sont dans la page [Systèmes compatibles](systemes).

## Les faire apparaître

- **Une nouvelle console** : redémarrez ES-RE. Une console n'est affichée que si son dossier contient au moins un jeu.
- **De nouveaux jeux dans une console déjà affichée** : **Menu principal > Paramètres des jeux > Mettre à jour les listes de jeux**.

![La liste des jeux d'une console](jeux.webp "Les jeux de ces captures sont inventés")

## Les jeux sur disque

Pour un jeu en plusieurs fichiers, comme `.cue` et `.bin`, gardez-les dans le même dossier. Le format `.chd` réunit tout dans un seul fichier et prend moins de place.

Un jeu PlayStation en plusieurs disques peut avoir un fichier `.m3u` : un simple texte avec le nom d'un disque par ligne.

```
Mon jeu (Disque 1).chd
Mon jeu (Disque 2).chd
```

## Un jeu n'apparaît pas ?

1. Vérifiez que l'extension du fichier fait partie de celles de [sa console](systemes).
2. Vérifiez le nom du dossier : `megadrive`, et non `Mega Drive`.
3. Regardez si un filtre est actif dans les [options d'affichage](vues).
