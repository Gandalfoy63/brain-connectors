Dans le shell d'un nœud Proxmox (**Shell** dans l'interface, ou en SSH en root) :

1. Créez l'utilisateur de Brain :

   ```sh
   pvesh create /access/users --userid brain@pve
   ```

2. Créez un rôle qui ne fait que lire :

   ```sh
   pvesh create /access/roles --roleid BrainRead --privs "Sys.Audit,VM.Audit,Datastore.Audit"
   ```

   Si l'assistant doit aussi démarrer et arrêter des machines, ajoutez `VM.PowerMgmt` à la liste.

3. Créez le jeton, avec ses propres droits :

   ```sh
   pvesh create /access/users/brain@pve/token/assistant --privsep 1
   ```

   La réponse donne `full-tokenid` et `value`, affichée une seule fois. Gardez `brain@pve!assistant=` suivi de `value` : c'est le jeton à saisir à l'étape suivante.

4. Donnez le rôle au jeton sur tout le cluster :

   ```sh
   pvesh set /access/acl --path / --roles BrainRead --tokens 'brain@pve!assistant'
   ```

5. Si l'interface est en https avec son certificat d'origine, ouvrez-la dans le navigateur, affichez le certificat et copiez son empreinte SHA-256. Brain ne fera confiance qu'à ce certificat.
