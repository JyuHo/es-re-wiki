L'arcade est différente des consoles : un jeu est une archive de plusieurs puces, liée à une version précise de l'émulateur.

## Les trois règles

1. **Ne renommez jamais une archive.** L'émulateur reconnaît `sfiii3.zip` à son nom, pas « Street Fighter III ».
2. **Ne la décompressez pas.**
3. **Utilisez des jeux faits pour votre émulateur.** Une archive prévue pour une autre version peut refuser de démarrer.

Vos jeux vont dans `~/ROMs/arcade`.

## MAME ou FBNeo ?

| Cœur | Points forts |
| --- | --- |
| **MAME** | Le plus de machines. C'est le choix par défaut d'ES-RE |
| **FinalBurn Neo** | Les grands jeux de combat et d'action en 2D. C'est lui qu'utilise [ES-ONLINE](versus) |

Choisissez le cœur dans les [options du jeu](options) ou de la console.

## Les BIOS de l'arcade

Certaines machines ont leur propre archive, à placer **à côté des jeux** : `neogeo.zip` pour la Neo Geo, par exemple.

## Parents et clones

Une version d'un jeu, comme la japonaise ou l'américaine, est un « clone ». Selon votre collection, elle peut avoir besoin de l'archive du jeu « parent » dans le même dossier.

## NAOMI et Atomiswave

Ces machines ont leur propre émulateur, **Flycast**, dans le [catalogue](catalogue). Leurs jeux vont dans `~/ROMs/naomi` et `~/ROMs/atomiswave`.

## Un jeu ne démarre pas ?

Essayez l'autre cœur. Si rien ne change, l'archive est sans doute prévue pour une autre version, ou il lui manque un fichier.
