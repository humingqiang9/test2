# Flask JSON API

This is a simple Flask application with routes that return JSON data.

## Files

- `flask_json_app.py`: The main Flask application with JSON routes
- `test_flask_app.py`: Unit tests for the Flask application

## Routes

1. `GET /` - Returns a welcome message in JSON format
2. `GET /api/data` - Returns sample data in JSON format

## Example Response

`GET /api/data` returns:
```json
{
  "message": "Hello, World!",
  "status": "success",
  "data": {
    "id": 123,
    "name": "Sample Data",
    "items": [
      "item1",
      "item2",
      "item3"
    ]
  }
}
```

## Running the Application

```bash
python3 flask_json_app.py
```

The application will start on `http://127.0.0.1:5000`.

## Running Tests

```bash
python3 -m unittest test_flask_app.py -v
```