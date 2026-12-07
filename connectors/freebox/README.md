# Freebox

Lets Brain's assistant read a Freebox (Freebox OS API): the internet link, the box itself, the local network and the devices it has seen, DHCP, Wi-Fi and the call log. Every call is a read; nothing is changed on the box.

## How Brain logs in

The Freebox has no fixed token. Brain asks the box for an app token as **Brain assistant**, someone confirms it on the box's screen, and Brain keeps the token encrypted. Before each call it opens a session: the box sends a challenge, Brain answers with its HMAC-SHA1 keyed by the token, and sends the session token in `X-Fbx-App-Auth`. See [the setup steps](guide.en.md) ([en français](guide.fr.md)).

Each Freebox connector in Brain is its own app on the box, so revoking one leaves the others working.

## Calls

| Operation | Method | Path |
| --------- | ------ | ---- |
| `connection_status` | GET | `/api/v4/connection/` |
| `connection_config` | GET | `/api/v4/connection/config/` |
| `ftth_status` | GET | `/api/v4/connection/ftth/` |
| `xdsl_status` | GET | `/api/v4/connection/xdsl/` |
| `ipv6_config` | GET | `/api/v4/connection/ipv6/config/` |
| `system_info` | GET | `/api/v4/system/` |
| `lan_config` | GET | `/api/v4/lan/config/` |
| `lan_interfaces` | GET | `/api/v4/lan/browser/interfaces/` |
| `lan_hosts` | GET | `/api/v4/lan/browser/{interface}/` |
| `lan_host` | GET | `/api/v4/lan/browser/{interface}/{hostid}/` |
| `dhcp_config` | GET | `/api/v4/dhcp/config/` |
| `dhcp_leases` | GET | `/api/v4/dhcp/dynamic_lease/` |
| `dhcp_static_leases` | GET | `/api/v4/dhcp/static_lease/` |
| `wifi_config` | GET | `/api/v2/wifi/config/` |
| `wifi_access_points` | GET | `/api/v2/wifi/ap/` |
| `wifi_stations` | GET | `/api/v2/wifi/ap/{id}/stations/` |
| `wifi_networks` | GET | `/api/v2/wifi/bss/` |
| `call_log` | GET | `/api/v4/call/log/` |

The Wi-Fi calls are under `/api/v2`, as the Freebox OS documentation gives them.
