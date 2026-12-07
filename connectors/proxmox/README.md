# Proxmox VE

Lets Brain's assistant read a Proxmox VE cluster (nodes, virtual machines, LXC containers, storage) and, if you allow it, start and shut down machines. Brain calls the [Proxmox VE API](https://pve.proxmox.com/wiki/Proxmox_VE_API) with an API token sent as `Authorization: PVEAPIToken=USER@REALM!TOKENID=UUID`.

## Prepare Proxmox

See [the setup steps](guide.en.md) ([en français](guide.fr.md)). In short: a `brain@pve` user, a token with privilege separation, and a role with `Sys.Audit`, `VM.Audit` and `Datastore.Audit` on `/`, plus `VM.PowerMgmt` to start and stop machines.

## Calls

| Operation            | Method | Path                                                 |
| -------------------- | ------ | ---------------------------------------------------- |
| `cluster_resources`  | GET    | `/api2/json/cluster/resources`                       |
| `cluster_status`     | GET    | `/api2/json/cluster/status`                          |
| `version`            | GET    | `/api2/json/version`                                 |
| `list_nodes`         | GET    | `/api2/json/nodes`                                   |
| `node_status`        | GET    | `/api2/json/nodes/{node}/status`                     |
| `list_vms`           | GET    | `/api2/json/nodes/{node}/qemu`                       |
| `list_containers`    | GET    | `/api2/json/nodes/{node}/lxc`                        |
| `list_storage`       | GET    | `/api2/json/nodes/{node}/storage`                    |
| `vm_status`          | GET    | `/api2/json/nodes/{node}/qemu/{vmid}/status/current` |
| `start_vm`           | POST   | `/api2/json/nodes/{node}/qemu/{vmid}/status/start`   |
| `shutdown_vm`        | POST   | `/api2/json/nodes/{node}/qemu/{vmid}/status/shutdown`|
| `container_status`   | GET    | `/api2/json/nodes/{node}/lxc/{vmid}/status/current`  |
| `start_container`    | POST   | `/api2/json/nodes/{node}/lxc/{vmid}/status/start`    |
| `shutdown_container` | POST   | `/api2/json/nodes/{node}/lxc/{vmid}/status/shutdown` |

In the assistant's **Demander** mode, every call is asked first.
