"""Task Tracker API - a deliberately small app used to demonstrate
packaging (Docker), delivery (GitHub Actions) and observation (Prometheus)."""
import os
import time
from threading import Lock

from flask import Flask, jsonify, request, g

app = Flask(__name__)

_tasks = {}
_next_id = 1
_lock = Lock()

# --- minimal Prometheus-format metrics (no extra dependency) ---
_req_total = {}      # (method, endpoint, status) -> count
_lat_sum = {}        # endpoint -> seconds
_lat_count = {}      # endpoint -> count
_START = time.time()


@app.before_request
def _start_timer():
    g.t0 = time.perf_counter()


@app.after_request
def _record(resp):
    ep = request.endpoint or "unknown"
    if ep != "metrics":
        key = (request.method, ep, str(resp.status_code))
        with _lock:
            _req_total[key] = _req_total.get(key, 0) + 1
            _lat_sum[ep] = _lat_sum.get(ep, 0.0) + (time.perf_counter() - g.t0)
            _lat_count[ep] = _lat_count.get(ep, 0) + 1
    return resp


@app.get("/")
def index():
    return jsonify(
        name="Task Tracker API",
        version=os.getenv("APP_VERSION", "dev"),
        endpoints=["/health", "/tasks", "/metrics"],
    )


@app.get("/health")
def health():
    return jsonify(status="ok", version=os.getenv("APP_VERSION", "dev"))


@app.get("/tasks")
def list_tasks():
    return jsonify(list(_tasks.values()))


@app.post("/tasks")
def create_task():
    global _next_id
    data = request.get_json(silent=True) or {}
    title = str(data.get("title", "")).strip()
    if not title:
        return jsonify(error="title is required"), 400
    with _lock:
        task = {"id": _next_id, "title": title, "done": False}
        _tasks[_next_id] = task
        _next_id += 1
    return jsonify(task), 201


@app.put("/tasks/<int:task_id>")
def complete_task(task_id):
    task = _tasks.get(task_id)
    if task is None:
        return jsonify(error="not found"), 404
    task["done"] = True
    return jsonify(task)


@app.delete("/tasks/<int:task_id>")
def delete_task(task_id):
    if _tasks.pop(task_id, None) is None:
        return jsonify(error="not found"), 404
    return "", 204


@app.get("/metrics")
def metrics():
    lines = [
        "# HELP app_requests_total Total HTTP requests.",
        "# TYPE app_requests_total counter",
    ]
    with _lock:
        for (m, ep, st), n in sorted(_req_total.items()):
            lines.append(f'app_requests_total{{method="{m}",endpoint="{ep}",status="{st}"}} {n}')
        lines += [
            "# HELP app_request_latency_seconds Request latency (sum/count).",
            "# TYPE app_request_latency_seconds summary",
        ]
        for ep in sorted(_lat_sum):
            lines.append(f'app_request_latency_seconds_sum{{endpoint="{ep}"}} {_lat_sum[ep]:.6f}')
            lines.append(f'app_request_latency_seconds_count{{endpoint="{ep}"}} {_lat_count[ep]}')
        lines += [
            "# HELP app_tasks Current number of stored tasks.",
            "# TYPE app_tasks gauge",
            f"app_tasks {len(_tasks)}",
            "# HELP app_uptime_seconds Seconds since start.",
            "# TYPE app_uptime_seconds gauge",
            f"app_uptime_seconds {time.time() - _START:.1f}",
        ]
    return "\n".join(lines) + "\n", 200, {"Content-Type": "text/plain; version=0.0.4"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8000")))
