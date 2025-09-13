import unittest
from flask_json_app import app

class FlaskTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()

    def test_home_route(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"message": "Welcome to the Flask JSON API"})

    def test_api_data_route(self):
        response = self.app.get('/api/data')
        self.assertEqual(response.status_code, 200)
        
        expected_data = {
            "message": "Hello, World!",
            "status": "success",
            "data": {
                "id": 123,
                "name": "Sample Data",
                "items": ["item1", "item2", "item3"]
            }
        }
        self.assertEqual(response.json, expected_data)

if __name__ == '__main__':
    unittest.main()