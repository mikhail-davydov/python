import unittest

from fastapi.testclient import TestClient

from .main import app


class TestItemAPI(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_get_item_success(self):
        response = self.client.get("/items/1")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"id": 1, "name": "Laptop", "price": 999.99})
        self.assertEqual(response.headers["content-type"], "application/json")

    def test_get_item_not_found(self):
        response = self.client.get("/items/999")
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"detail": "Item not found"})
        self.assertIn("application/json", response.headers["content-type"])


if __name__ == "__main__":
    unittest.main()
