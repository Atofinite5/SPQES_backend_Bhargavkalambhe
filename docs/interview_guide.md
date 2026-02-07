# SPQES Code Interview Guide

This guide helps you explain the Service Provider Quality Evaluation System (SPQES) to an interviewer confidently.

## 1. The "Elevator Pitch" (Project Overview)
**Goal**: Briefly state what you built and why.

> "I designed a backend system for evaluating service provider quality. The core challenge was to take diverse inputs—like experience, project history, and client ratings—and synthesize them into a normalized 0-100 quality score with a clear classification (Low/Medium/High). I focused on **modularity**, **data validation**, and **testability** using Python and FastAPI."

---

## 2. Architecture Walkthrough
**Goal**: Show you understand software design patterns.

*   **Layered Design**: Explain that you separated concerns to keep the code clean.
    *   **API Layer (`main.py`)**: Handles HTTP requests and response formatting. It's the "front door."
    *   **Service Layer (`services.py`)**: Contains the *pure business logic*. It doesn't know about HTTP or Databases. This makes it easy to unit test.
    *   **Schema Layer (`schemas.py`)**: Uses **Pydantic** for strong type enforcement and validation.
*   **Data Flow**: "Data comes in via the API -> is validated by Pydantic -> processed by the Service -> and stored."

---

## 3. Key Code Highlights (Deep Dive)

### A. Robust Validation (`schemas.py`)
*   **Point out**: `EvaluationInput` class.
*   **Say**: "I used Pydantic's `Field` to enforce constraints at the gate. For example, `client_rating` is constrained between 0 and 5. This prevents 'garbage in' and reduces error checking code in the business logic."

### B. Business Logic & Scoring (`services.py`)
*   **Point out**: `EvaluationService` class.
*   **Say**: "I encapsulated the scoring rules in a service class. Each metric (Experience, Projects, etc.) has its own calculation method.
    *   **Hard Caps**: I implemented `min(score, max_allowed)` to handle edge cases where a user has 50 years of experience but shouldn't break the 25-point scale.
    *   **Rounding**: I handled floating-point precision to ensure scores like `19.999` don't cause issues."

### C. The API (`main.py`)
*   **Point out**: `/submit` endpoint.
*   **Say**: "The API is simple. It accepts JSON, calls the service, and returns the result. I used dependency injection for the service (instantiated globally here, but easily mockable)."

---

## 4. Handling Edge Cases (The "Senior" Touch)
Interviewers love hearing about what could go wrong.

1.  **Boundary Scores**: "I handled the transition from Low to Medium carefully. A score of 39.9 is Low, 40.0 is Medium. My logic uses explicit `<` and `>=` operators."
2.  **Invalid Data**: "If someone sends negative years of experience, Pydantic raises a 422 error automatically. I don't need to write `if years < 0` checks everywhere."
3.  **Extensibility**: "Because I used an Enum for `SkillLevel`, adding a 'Master' level later would be easy—just update the Enum and the mapping dictionary."

---

## 5. Database Design Choices
*   **SQL (Schema)**: "I designed a normalized SQL schema because the data is structured and relational. We might want to query 'Average score by Skill Level', which SQL is great for."
*   **NoSQL (JSON)**: "However, if the evaluation criteria change frequently (e.g., adding new dynamic fields), a NoSQL document store would allow for flexible schema evolution."

---

## 6. Future Improvements (If asked)
*   **Persistence**: "Currently, it uses an in-memory dictionary. I would replace this with PostgreSQL using SQLAlchemy or Tortoise ORM."
*   **Authentication**: "I would add JWT authentication to ensure only authorized clients can submit evaluations."
*   **Caching**: "For frequent fetches, I could cache results in Redis."
