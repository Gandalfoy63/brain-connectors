Brain se connecte comme une application de la Freebox, sans mot de passe à saisir :

1. Brain doit joindre la Freebox sur le réseau local. Gardez l'adresse `http://mafreebox.freebox.fr`, ou saisissez celle de la box, souvent `http://192.168.1.254`.
2. Placez-vous devant le Freebox Server : juste après l'installation, Brain demande l'autorisation et son écran affiche la demande de **Brain assistant**.
3. Validez-la avec les flèches de la box. La fenêtre de Brain se met à jour seule.
4. Pour que l'assistant puisse modifier la box (redirections de ports, baux DHCP, noms d'appareils, Wi-Fi, redémarrage), donnez à **Brain assistant** la permission **Modification des réglages de la Freebox** dans la gestion des accès de Freebox OS, onglet des applications. Sans elle, ces appels sont refusés avec `insufficient_rights`, et les lectures marchent.
5. Le journal d'appels demande en plus la permission des appels, dans la même liste.

Chaque appel porte un risque. En mode **Auto jusqu'à faible**, l'assistant lit, réserve une adresse, renomme ou réveille un appareil sans demander. **Auto jusqu'à moyen** ajoute les redirections de ports et la suppression d'une réservation. Couper le Wi-Fi et redémarrer la box sont toujours demandés, sauf en mode **Automatique**.

Pour révoquer l'accès plus tard, supprimez **Brain assistant** de la même liste.
