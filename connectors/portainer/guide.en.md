Brain calls Portainer's API with an access token, which has the same rights as its user.

1. In Portainer, create a user `brain` (**Users**, then **Add user**) and give it access to only the environments the assistant should see. An administrator user sees and changes everything.
2. Log in to Portainer as `brain`, click the user name at the top right, then **My account**.
3. In **Access tokens**, click **Add access token**, name it `assistant`, confirm the password, and copy the token, shown only once. That is the token to type in the next step.
4. Portainer answers over https on port `9443` with a self-signed certificate by default. Open it in the browser, show the certificate and copy its SHA-256 fingerprint: Brain will trust that certificate only.

In **Demander** mode, the assistant asks before every call, including before starting or stopping a container or a stack.
