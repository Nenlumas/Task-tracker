import unittest

from app.main import app


class TaskApiTests(unittest.TestCase):
    def setUp(self):
        self.c = app.test_client()

    def test_index(self):
        r = self.c.get("/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json()["name"], "Task Tracker API")

    def test_health(self):
        r = self.c.get("/health")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json()["status"], "ok")

    def test_create_and_list(self):
        r = self.c.post("/tasks", json={"title": "write report"})
        self.assertEqual(r.status_code, 201)
        tid = r.get_json()["id"]
        titles = [t["title"] for t in self.c.get("/tasks").get_json()]
        self.assertIn("write report", titles)
        self.assertEqual(self.c.put(f"/tasks/{tid}").get_json()["done"], True)
        self.assertEqual(self.c.delete(f"/tasks/{tid}").status_code, 204)

    def test_validation_and_404(self):
        self.assertEqual(self.c.post("/tasks", json={}).status_code, 400)
        self.assertEqual(self.c.put("/tasks/9999").status_code, 404)

    def test_metrics_exposed(self):
        self.c.get("/health")
        body = self.c.get("/metrics").get_data(as_text=True)
        self.assertIn("app_requests_total", body)
        self.assertIn("app_tasks", body)


if __name__ == "__main__":
    unittest.main()
