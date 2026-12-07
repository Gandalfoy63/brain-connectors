In the shell of a Proxmox node (**Shell** in the interface, or SSH as root):

1. Create Brain's user:

   ```sh
   pvesh create /access/users --userid brain@pve
   ```

2. Create a role that only reads:

   ```sh
   pvesh create /access/roles --roleid BrainRead --privs "Sys.Audit,VM.Audit,Datastore.Audit"
   ```

   If the assistant should also start and stop machines, add `VM.PowerMgmt` to the list.

3. Create the token, with its own rights:

   ```sh
   pvesh create /access/users/brain@pve/token/assistant --privsep 1
   ```

   The answer gives `full-tokenid` and `value`, shown only once. Keep `brain@pve!assistant=` followed by `value`: that is the token to type in the next step.

4. Give the role to the token on the whole cluster:

   ```sh
   pvesh set /access/acl --path / --roles BrainRead --tokens 'brain@pve!assistant'
   ```

5. If the interface uses https with its original certificate, open it in the browser, show the certificate and copy its SHA-256 fingerprint. Brain will trust that certificate only.
