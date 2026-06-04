# Jokes Service

A simple Flask API that returns 3 random jokes from a hardcoded list.

## Endpoint

- `GET /api/jokes` → JSON array of 3 joke strings
  - Response status: 200 OK
  - Example:
    ```json
    [
      "Why do programmers prefer dark mode? Because light attracts bugs.",
      "I told my computer I needed a break. Now it won't stop sending me vacation ads.",
      "How many programmers does it take to change a light bulb? None, that's a hardware problem."
    ]
    ```

## Run locally

1. Create and activate a virtual environment (optional):
   ```
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Start the Flask development server:
   ```
   python app.py
   ```
   The API will be available at `http://localhost:5000/api/jokes`.

## Run with Docker

```
docker build -t jokes-service .
docker run -p 5000:5000 jokes-service
```

## Run tests

```
pytest tests/
```

## Notes

- Jokes are hardcoded as per ADR-001 (no persistence, no external API).
- Intended for demonstration / toy use only.
