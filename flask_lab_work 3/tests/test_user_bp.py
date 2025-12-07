import unittest
from app import app

class FlaskAppTestCase(unittest.TestCase):
    def setUp(self):
        """Налаштування перед кожним тестом."""
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_greetings_page(self):
        """Тест маршруту /users/hi/<name>."""
        # Перевіряємо, чи працює сторінка привітання
        response = self.client.get("/users/hi/John?age=30")
        self.assertEqual(response.status_code, 200)
        # Перевіряємо, чи є на сторінці ім'я JOHN (воно має бути великими літерами)
        self.assertIn(b"JOHN", response.data)
        self.assertIn(b"30", response.data)

    def test_admin_page(self):
        """Тест маршруту /users/admin, який перенаправляє."""
        # follow_redirects=True означає, що тест піде за перенаправленням
        response = self.client.get("/users/admin", follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        # Адмін перенаправляє на Administrator, перевіряємо це
        self.assertIn(b"ADMINISTRATOR", response.data)
        self.assertIn(b"45", response.data)

if __name__ == "__main__":
    unittest.main()