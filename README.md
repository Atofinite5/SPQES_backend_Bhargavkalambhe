# Service Provider Quality Evaluation System (SPQES) Backend

This is the backend system for SPQES, built with FastAPI.

## Project Structure

- `app/`: Contains the application code.
  - `main.py`: API endpoints.
  - `services.py`: Business logic and scoring rules.
  - `schemas.py`: Pydantic models for data validation.
- `docs/`: Design documentation.
  - `architecture_and_design.md`: System architecture, edge cases, and design explanations.
  - `schema.sql`: SQL database schema.
  - `nosql_structure.json`: NoSQL document structure.
- `tests/`: Unit tests.

## Setup and Running

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the Server**:
    ```bash
    uvicorn app.main:app --reload
    ```
    The API will be available at `http://127.0.0.1:8000`.
    Interactive documentation is at `http://127.0.0.1:8000/docs`.

3.  **Run Tests**:
    ```bash
    pytest tests/test_main.py
    ```

## API Usage

### Submit Evaluation
**POST** `/submit`
```json
{
  "provider_id": "123",
  "years_of_experience": 5.0,
  "completed_projects": 10,
  "primary_skill_level": "Advanced",
  "client_rating": 4.5,
  "profile_completeness": 90.0
}
```

### Fetch Result
**GET** `/fetch/{provider_id}`
