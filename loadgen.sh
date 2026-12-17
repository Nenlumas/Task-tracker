#!/usr/bin/env bash
# Generates mixed traffic (including 404s) so the dashboards have data.
URL=${1:-http://localhost:8000}
for i in $(seq 1 ${2:-200}); do
  curl -s -X POST "$URL/tasks" -H 'Content-Type: application/json' -d "{\"title\":\"task $i\"}" >/dev/null
  curl -s "$URL/tasks" >/dev/null
  curl -s -X PUT "$URL/tasks/$i" >/dev/null
  curl -s -X PUT "$URL/tasks/99999" >/dev/null   # deliberate 404
  sleep 0.2
done
