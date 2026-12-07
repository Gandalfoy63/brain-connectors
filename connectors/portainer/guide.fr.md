Brain appelle l'API de Portainer avec un jeton d'accès, qui donne les mêmes droits que son utilisateur.

1. Dans Portainer, créez un utilisateur `brain` (**Users**, puis **Add user**) et donnez-lui accès aux seuls environnements que l'assistant doit voir. Un utilisateur administrateur voit et modifie tout.
2. Connectez-vous à Portainer en tant que `brain`, cliquez sur le nom d'utilisateur en haut à droite, puis **My account**.
3. Dans **Access tokens**, cliquez sur **Add access token**, nommez-le `assistant`, confirmez le mot de passe, et copiez le jeton affiché une seule fois. C'est le jeton à saisir à l'étape suivante.
4. Portainer répond en https sur le port `9443` avec un certificat autosigné par défaut. Ouvrez-le dans le navigateur, affichez le certificat et copiez son empreinte SHA-256 : Brain ne fera confiance qu'à ce certificat.

En mode **Demander**, l'assistant demande avant chaque appel, et avant de démarrer ou d'arrêter un conteneur ou une stack.
