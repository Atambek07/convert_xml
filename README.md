# XML Converter API

A Django REST Framework API that converts text input to XML format.

## Features

- POST endpoint for text-to-XML conversion
- Custom XML rendering using Django REST Framework
- Proper error handling for invalid requests
- Clean API structure following Django best practices

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Run migrations:
   ```
   python manage.py migrate
   ```

3. Start the development server:
   ```
   python manage.py runserver
   ```

## API Usage

### Convert Text to XML

**Endpoint:** `POST /api/convert/`

**Request Body:**
```json
{
    "text": "Your text to convert to XML"
}
```

**Response:**
```xml
<?xml version="1.0" encoding="utf-8"?>
<response>
    <text>Your text to convert to XML</text>
</response>
```

**Example using curl:**
```bash
curl -X POST -H "Content-Type: application/json" -d '{"text":"Hello World"}' http://localhost:8000/api/convert/
```

## Error Handling

- Missing 'text' parameter: 400 Bad Request
- Using methods other than POST: 405 Method Not Allowed