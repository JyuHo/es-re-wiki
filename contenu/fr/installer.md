Un paquet par système : téléchargez-le, installez-le, puis lancez ES-RE depuis le menu des applications.

## Choisir son paquet

Prenez le fichier de votre système dans la [dernière version](https://github.com/JyuHo/emulationstation-re/releases/latest), puis ouvrez un terminal dans le dossier du téléchargement. Remplacez `<version>` par le numéro du fichier.

[[onglets]]

### Arch, CachyOS

```
sudo pacman -U emulationstation-re-<version>-1-x86_64.pkg.tar.zst
```

### Fedora 44+

```
sudo dnf install ./emulationstation-re-<version>-1.x86_64.rpm
```

Activez d'abord [RPM Fusion Free](https://rpmfusion.org/Configuration) : ES-RE a besoin de libvlc, que Fedora ne fournit pas.

### Debian trixie

```
sudo apt install ./emulationstation-re_<version>_amd64.deb
```

### Raspberry Pi

```
sudo apt install ./emulationstation-re_<version>_arm64.deb
```

Pour un Raspberry Pi 4 ou plus récent, avec Debian trixie ou Armbian.

[[/onglets]]

## Premier démarrage

1. Lancez **EmulationStation** depuis le menu des applications.
2. Maintenez un bouton de la manette pour [la configurer](manette).
3. Installez vos émulateurs depuis le menu [Catalogue d'émulateurs](catalogue).
4. [Ajoutez vos jeux](jeux) dans `~/ROMs/<système>`, par exemple `~/ROMs/snes`.
5. Redémarrez ES-RE : un système apparaît dès que son dossier contient un jeu.

!!! attention
    **ES-RE est livré sans jeu ni BIOS.** Utilisez vos propres copies.

## Mettre à jour

Les versions suivantes s'installent depuis ES-RE, dans **Menu principal > Mises à jour & téléchargements > Vérifier les mises à jour**.

![Le menu Mises à jour & téléchargements](maj.webp "Le menu des mises à jour")

- **Canal de mise à jour** : *Stable* ne propose que les versions finales. *Bêta* propose aussi les pré-versions, pour essayer les nouveautés en premier. En revenant sur *Stable*, ES-RE propose de réinstaller la dernière version finale.
- **Vérifier les mises à jour au démarrage** : une notification apparaît en haut à droite quand une version est sortie.

ES-RE contrôle le fichier téléchargé avant de l'installer. Il a besoin de `curl` et de `pkexec`, déjà présents sur la plupart des systèmes de bureau.
