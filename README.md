# Task Tracker - From Code to Production (ESOF401 Final Assignment)

Small Flask REST API packaged with **Docker**, delivered by **GitHub Actions**
and observed with **Prometheus** (+ **Grafana** as the optional 4th tool).

## Run everything locally
```bash
git clone <YOUR_REPO_URL> && cd <repo>
docker compose up --build -d
curl localhost:8000/health
./loadgen.sh            # generate traffic
```
| Service    | URL                      |
|------------|--------------------------|
| App        | http://localhost:8000    |
| Prometheus | http://localhost:9090    |
| Grafana    | http://localhost:3000 (admin / admin) |

## API
`GET /health` · `GET /tasks` · `POST /tasks {"title": "..."}` · `PUT /tasks/<id>` · `DELETE /tasks/<id>` · `GET /metrics`

## Tests
`python -m unittest discover -s tests -v`

## CI/CD secrets (GitHub -> Settings -> Secrets)
`DEPLOY_HOST`, `DEPLOY_USER`, `DEPLOY_SSH_KEY` (target Linux server with Docker installed).
