import unittest
from app import app

class FlaskProductTestCase(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_products_list(self):
        """Тест маршруту /products/all"""
        response = self.client.get("/products/all")
        self.assertEqual(response.status_code, 200)
        # Перевіряємо, чи є на сторінці слово "Python"
        self.assertIn(b"Python", response.data)

if __name__ == "__main__":
    unittest.main()