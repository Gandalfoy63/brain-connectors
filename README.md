# Brain connectors

Ready-made connectors for [Brain](https://github.com/Gandalfoy63)'s assistant: each one lets the assistant call a service of the house or the network through Brain, with the service's token kept encrypted in Brain.

| Connector                            | Kind     | What the assistant can do                                        |
| ------------------------------------ | -------- | ---------------------------------------------------------------- |
| [Proxmox VE](connectors/proxmox)     | REST API | Read nodes, VMs, containers and storage; start and stop machines |
| [Freebox](connectors/freebox)        | REST API | Read the internet link, devices, DHCP, Wi-Fi and calls; open ports, reserve addresses, wake devices, reboot |
| [Portainer](connectors/portainer)    | REST API | Read environments, stacks and containers; start, stop and restart them |

## Use it in Brain

Set the shared catalogue's address in Brain's configuration, then restart Brain:

```sh
APP_CONNECTOR_CATALOG_URL=https://raw.githubusercontent.com/Gandalfoy63/brain-connectors/main/catalog.json
```

The connectors then appear in **Réglages de l'assistant > Catalogue**, with **Installer** opening a four-step wizard: what the connector does, how to prepare the service, its address and token, and a review.

## Add or change a connector

1. Create `connectors/<name>/` with:
   - `connector.json`: the entry, without `logoSvg` and `guide`.
   - `logo.svg`: the service's logo, a plain SVG of at most 20000 characters.
   - `guide.fr.md` and `guide.en.md`: the steps to prepare the service, in Markdown.
   - `README.md`: the same steps for people reading this repository.
2. Run `python3 build.py` to rebuild `catalog.json`.
3. Open a pull request. Brain reads the catalogue again within the hour after it is merged.

An entry never holds a token or anything about one house: addresses are examples (`"isUrlExample": true`) that each person replaces in the wizard.

## Logos

Logos are trademarks of their owners, shown only to name their service. The Proxmox and Portainer marks come from [Simple Icons](https://simpleicons.org). The Freebox has no mark there, so its logo is the [Lucide](https://lucide.dev) router icon (ISC license).
