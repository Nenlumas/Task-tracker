# Runbook: do these steps in order (about 30-45 min)

## A. Local run (Docker + Prometheus + Grafana)  -> Report sections 5.1, 5.3, 5.4
1. Install Docker Desktop (includes Compose). Check: `docker --version`
2. In this folder: `docker compose up --build -d`
3. `docker ps` -> app shows (healthy).  [Screenshot: Fig 4]
4. `curl localhost:8000/health`
5. Open http://localhost:9090/targets -> task-tracker UP.  [Fig 7]
6. Run `./loadgen.sh` (Windows: use Git Bash or WSL). In Prometheus run:
   `sum by (endpoint) (rate(app_requests_total[1m]))`.  [Fig 8]
7. Open http://localhost:3000 (admin/admin) -> dashboard "Task Tracker".  [Fig 10]
8. `docker stop <app container name from docker ps>`, wait 20 s ->
   http://localhost:9090/alerts shows AppDown FIRING.  [Fig 9]  Then `docker start <same name>`.

## B. GitHub + CI/CD  -> Report sections 2, 5.2, 6
1. Create a PUBLIC repo on github.com named `task-tracker`.
2. In this folder:
   git init && git add . && git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/<you>/task-tracker.git
   git push -u origin main
3. Actions tab: `test` and `build-and-push` go green (deploy fails until step 5).  [Fig 5]
4. Repo -> Packages -> the image -> Package settings -> make Public.  [Fig 6]
5. Deploy target: any Linux VM with Docker. Add repo secrets DEPLOY_HOST, DEPLOY_USER,
   DEPLOY_SSH_KEY (private key), then re-run the workflow.
   No server? Remove the `deploy` job and demonstrate deployment with `docker compose` locally.
6. Change code on a branch -> pull request (green check, Fig 11) -> merge (Fig 12)
   -> `curl http://<server>:8000/health` shows the new commit SHA (Fig 13).

## C. Finish the report
Fill every yellow [[ ... ]] placeholder (Ctrl+F "[["), your name/ID/department on the cover,
and write Section 8 in your own words.
