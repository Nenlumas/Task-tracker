# Task Tracker - From Code to Production (ESOF401 Final Assignment)
Demonstration change for the pull request.
Small Flask REST API **packaged** with Docker, **delivered** by GitHub Actions and
**observed** with Prometheus (+ Grafana as the optional 4th tool).

Repository: https://github.com/Nenlumas/Task-tracker

## Important: the links below only work on the computer that runs the stack
`localhost` means "this computer". To open the app, Prometheus and Grafana, start the
stack first (it needs Git and Docker Desktop), then use the links.

## Run everything locally
```bash
git clone https://github.com/Nenlumas/Task-tracker.git
cd Task-tracker
docker compose up --build -d
docker ps                      # the app should be (healthy)
./loadgen.sh                   # optional: generate traffic (Git Bash / WSL on Windows)
```
Stop it with `docker compose down`.

| Service    | URL (after `docker compose up`)                    | What you see |
|------------|-----------------------------------------------------|--------------|
| App        | http://localhost:8000                               | JSON with the app name and its endpoints (try also `/health`) |
| Metrics    | http://localhost:8000/metrics                       | Prometheus-format metrics |
| Prometheus | http://localhost:9090/targets                       | `task-tracker` marked UP |
| Grafana    | http://localhost:3000 (login `admin` / `admin`)     | Dashboards > **Task Tracker** |

## API
`GET /health` | `GET /tasks` | `POST /tasks {"title": "..."}` | `PUT /tasks/<id>` | `DELETE /tasks/<id>` | `GET /metrics`

## Tests
`python -m unittest discover -s tests -v`

## CI/CD (GitHub Actions)
On every push to `main`: test, build and push the image to GHCR, then pull that image and
smoke-test it (`/health` must report the commit SHA). Deployment to a server over SSH is
optional and only runs if the secrets `DEPLOY_HOST`, `DEPLOY_USER` and `DEPLOY_SSH_KEY` exist.
