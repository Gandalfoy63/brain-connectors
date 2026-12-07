# Portainer

Lets Brain's assistant read Portainer's Docker environments, stacks and containers, and start, stop and restart them. Brain calls the [Portainer API](https://docs.portainer.io/api/docs) with an access token in the `X-API-Key` header ([Accessing the Portainer API](https://docs.portainer.io/api/access)).

## Prepare Portainer

See [the setup steps](guide.en.md) ([en français](guide.fr.md)). In short: a `brain` user limited to the environments the assistant may see, and an access token created as that user.

## Calls

| Operation | Method | Path |
| --------- | ------ | ---- |
| `list_environments` | GET | `/api/endpoints` |
| `environment` | GET | `/api/endpoints/{environment}` |
| `environment_dashboard` | GET | `/api/docker/{environment}/dashboard` |
| `list_containers` | GET | `/api/endpoints/{environment}/docker/containers/json` |
| `container` | GET | `/api/endpoints/{environment}/docker/containers/{container}/json` |
| `start_container` | POST | `/api/endpoints/{environment}/docker/containers/{container}/start` |
| `stop_container` | POST | `/api/endpoints/{environment}/docker/containers/{container}/stop` |
| `restart_container` | POST | `/api/endpoints/{environment}/docker/containers/{container}/restart` |
| `list_stacks` | GET | `/api/stacks` |
| `stack` | GET | `/api/stacks/{id}` |
| `stack_file` | GET | `/api/stacks/{id}/file` |
| `start_stack` | POST | `/api/stacks/{id}/start` |
| `stop_stack` | POST | `/api/stacks/{id}/stop` |
| `version` | GET | `/api/system/version` |

The container calls go through Portainer's gateway to the environment's Docker Engine API (`/api/endpoints/<id>/docker`), as Portainer's [API usage examples](https://docs.portainer.io/api/examples) describe. Paths and parameters come from the Portainer CE 2.45.4 API reference and Docker Engine API v1.47.
