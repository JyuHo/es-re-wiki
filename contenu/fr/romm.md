RomM est un serveur que vous installez chez vous pour ranger vos jeux. ES-RE peut parcourir sa bibliothèque et y synchroniser vos parties.

## Ce que vous pouvez faire

- **Voir** les jeux du serveur dans les listes d'ES-RE, avec leurs jaquettes.
- **Télécharger** un jeu au moment de le lancer.
- **Retrouver** vos favoris et vos collections.
- **Synchroniser** vos sauvegardes entre plusieurs appareils.
- **Récupérer** les BIOS de votre serveur.

Il faut **RomM 5.4** ou une version plus récente de la série 5.4.

## Se connecter

1. Ouvrez **Menu principal > Comptes et services > RomM**.
2. Activez l'intégration et entrez l'adresse du serveur.
3. **Tester la connexion** vérifie qu'il répond.
4. **Appairer cet appareil** affiche un code à scanner avec votre téléphone, puis à approuver.
5. Lancez la synchronisation de la bibliothèque.

!!! note
    Pour un serveur HTTPS avec un certificat fait par vous, activez **Autoriser un certificat auto-signé**.

## Vos sauvegardes

La synchronisation des sauvegardes est désactivée au départ. Une fois activée, ES-RE compare les fichiers avant et après chaque partie.

Si la sauvegarde a changé des deux côtés, il vous demande laquelle garder. L'ancienne est copiée dans `~/.config/emulationstation/romm/save-backups`.

## Les BIOS

Le menu **BIOS** de RomM télécharge tout ce que propose le serveur, ou seulement ce qui vous manque.
