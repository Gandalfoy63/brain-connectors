# Freebox

Lets Brain's assistant read and change a Freebox (Freebox OS API): it reads the internet link, the box itself, the local network and the devices it has seen, DHCP, Wi-Fi and the call log, and it can open ports, reserve addresses, rename and wake devices, turn the Wi-Fi on or off and reboot the box. Changes need the box's settings permission; see [the setup steps](guide.en.md).

## How Brain logs in

The Freebox has no fixed token. Brain asks the box for an app token as **Brain assistant**, someone confirms it on the box's screen, and Brain keeps the token encrypted. Before each call it opens a session: the box sends a challenge, Brain answers with its HMAC-SHA1 keyed by the token, and sends the session token in `X-Fbx-App-Auth`. See [the setup steps](guide.en.md) ([en français](guide.fr.md)).

Each Freebox connector in Brain is its own app on the box, so revoking one leaves the others working.

## Calls

| Operation | Method | Path | Risk |
| --------- | ------ | ---- | ---- |
| `connection_status` | GET | `/api/v4/connection/` | Low |
| `connection_config` | GET | `/api/v4/connection/config/` | Low |
| `ftth_status` | GET | `/api/v4/connection/ftth/` | Low |
| `xdsl_status` | GET | `/api/v4/connection/xdsl/` | Low |
| `ipv6_config` | GET | `/api/v4/connection/ipv6/config/` | Low |
| `system_info` | GET | `/api/v4/system/` | Low |
| `lan_config` | GET | `/api/v4/lan/config/` | Low |
| `lan_interfaces` | GET | `/api/v4/lan/browser/interfaces/` | Low |
| `lan_hosts` | GET | `/api/v4/lan/browser/{interface}/` | Low |
| `lan_host` | GET | `/api/v4/lan/browser/{interface}/{hostid}/` | Low |
| `dhcp_config` | GET | `/api/v4/dhcp/config/` | Low |
| `dhcp_leases` | GET | `/api/v4/dhcp/dynamic_lease/` | Low |
| `dhcp_static_leases` | GET | `/api/v4/dhcp/static_lease/` | Low |
| `wifi_config` | GET | `/api/v2/wifi/config/` | Low |
| `wifi_access_points` | GET | `/api/v2/wifi/ap/` | Low |
| `wifi_stations` | GET | `/api/v2/wifi/ap/{id}/stations/` | Low |
| `wifi_networks` | GET | `/api/v2/wifi/bss/` | Low |
| `call_log` | GET | `/api/v4/call/log/` | Low |
| `list_port_forwards` | GET | `/api/v4/fw/redir/` | Low |
| `add_port_forward` | POST | `/api/v4/fw/redir/` | Medium |
| `update_port_forward` | PUT | `/api/v4/fw/redir/{redir_id}` | Medium |
| `delete_port_forward` | DELETE | `/api/v4/fw/redir/{redir_id}` | Medium |
| `add_static_lease` | POST | `/api/v4/dhcp/static_lease/` | Low |
| `delete_static_lease` | DELETE | `/api/v4/dhcp/static_lease/{id}` | Medium |
| `rename_device` | PUT | `/api/v4/lan/browser/{interface}/{hostid}/` | Low |
| `wake_device` | POST | `/api/v4/lan/wol/{interface}/` | Low |
| `set_wifi` | PUT | `/api/v2/wifi/config/` | High |
| `reboot` | POST | `/api/v4/system/reboot/` | High |

A risk says how much harm a wrong call does: Low reads or is easy to undo, Medium opens or closes ports or moves an address, High cuts the network. Brain's assistant runs calls up to the risk its mode allows and asks for the others.

The Wi-Fi calls are under `/api/v2`, as the Freebox OS documentation gives them.
