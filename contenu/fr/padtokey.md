Certains émulateurs ne se pilotent qu'au clavier. PadToKey transforme les boutons de la manette en touches.

## Créer un profil

Ouvrez les [options du jeu](options) et choisissez **Créer un profil PadToKey**. L'entrée n'existe que pour les émulateurs qui en ont besoin.

Pour chaque bouton, ou combinaison comme <kbd>Hotkey</kbd> + <kbd>Start</kbd>, choisissez la touche à envoyer. Un stick peut aussi **déplacer la souris**.

Pour toute une console, créez le profil depuis ses options.

## Les fichiers

Un profil est un fichier `.keys` :

- pour un jeu, à côté de lui : `mon-jeu.keys` ;
- pour une console : `~/.config/emulationstation/padtokey/<système>.keys`.

Cet exemple quitte avec <kbd>Hotkey</kbd> + <kbd>Start</kbd>, et clique avec R2 :

```json
{
  "actions_player1": [
    {
      "trigger": ["hotkey", "start"],
      "type": "key",
      "target": ["KEY_LEFTCTRL", "KEY_Q"]
    },
    { "trigger": "joystick2", "type": "mouse" },
    { "trigger": "r2", "type": "key", "target": "BTN_LEFT" }
  ]
}
```

!!! note
    La manette continue d'envoyer ses boutons à l'émulateur. PadToKey ajoute des touches, il ne remplace pas la manette.

## Rien ne se passe ?

ES-RE a besoin d'accéder à `/dev/uinput`. Cherchez `PadToKey: cannot open /dev/uinput` dans [le journal](fichiers) : si la ligne y est, votre système refuse cet accès.
