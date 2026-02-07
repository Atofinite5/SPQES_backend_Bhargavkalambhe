# SPQES System Architecture and Design

## 1. System Architecture

The system follows a layered architecture pattern to ensure separation of concerns, scalability, and maintainability.

### Architecture Diagram

```mermaid
graph TD
    User[Client / Frontend] -->|HTTPS Request| API[API Layer (FastAPI)]
    API -->|Validate Data| Pydantic[Data Validation (Pydantic)]
    Pydantic -->|Valid Data| Logic[Business Logic Layer (Service)]
    Logic -->|Calculate Score| Logic
    Logic -->|Store Result| DB[(Data Storage)]
    
    subgraph "Backend System"
        API
        Pydantic
        Logic
    end
    
    subgraph "Storage Options"
        DB
    end
```

### Component Explanation

1.  **API Layer (FastAPI)**:
    *   **Responsibility**: Handles incoming HTTP requests (`/submit`, `/fetch`), performs initial request validation, and routes requests to the appropriate service.
    *   **Technology**: Python FastAPI for high performance and automatic documentation (Swagger UI).

2.  **Data Validation (Pydantic)**:
    *   **Responsibility**: Ensures that input data meets the required format and constraints (e.g., `client_rating` between 0 and 5).
    *   **Benefit**: Prevents invalid data from reaching the logic layer, ensuring robustness.

3.  **Business Logic Layer (Service)**:
    *   **Responsibility**: Contains the core scoring algorithms and rules. It is decoupled from the API and Database layers, making it easy to test and modify.
    *   **Functions**: Calculates scores for experience, projects, skills, ratings, and completeness; determines the final category.

4.  **Storage Layer**:
    *   **Responsibility**: Persists evaluation results.
    *   **SQL (PostgreSQL)**: Ideal for structured data and complex queries/analytics.
    *   **NoSQL (MongoDB)**: Ideal for storing the raw JSON result if the schema is expected to evolve frequently.

## 2. Edge Case Handling

Ensuring robustness requires handling various edge cases effectively. Here are 4 critical scenarios:

### Scenario 1: Boundary Value Handling
*   **Description**: A user receives a score that is exactly on the boundary of a category (e.g., 39.9 vs 40.0).
*   **Handling**: The logic uses explicit operators (`<` vs `>=`).
    *   Low: `Score < 40`
    *   Medium: `40 <= Score < 70`
    *   High: `Score >= 70`
*   **Result**: A score of 40.0 is strictly categorized as "Medium", eliminating ambiguity.

### Scenario 2: Invalid or Out-of-Range Inputs
*   **Description**: A user submits a `client_rating` of 6.0 or `years_of_experience` as -5.
*   **Handling**: Pydantic validators enforce constraints at the API boundary.
    *   `client_rating`: `le=5.0`, `ge=0`
    *   `years_of_experience`: `ge=0`
*   **Result**: The API returns a `422 Unprocessable Entity` error with a clear message, preventing the system from processing bad data.

### Scenario 3: Extreme Values (Cap Enforcement)
*   **Description**: A super-user has 50 years of experience or 500 projects. Without caps, their score might exceed the section maximums or the total 100.
*   **Handling**: The scoring logic implements hard caps for each section.
    *   `Experience`: `min(calculated_score, 25)`
    *   `Projects`: `min(calculated_score, 25)`
    *   `Total Score`: `min(sum_of_parts, 100)`
*   **Result**: The system remains balanced. A user with 100 years of experience gets the same max points (25) as someone with 8 years (the max threshold), ensuring the score reflects "Expert" status without breaking the scale.

### Scenario 4: Precision and Rounding Issues
*   **Description**: Floating point arithmetic can lead to results like `79.9999999` instead of `80`.
*   **Handling**:
    *   All intermediate calculations (e.g., rating score) are rounded to 2 decimal places.
    *   The final sum is also safe-guarded.
*   **Result**: The output is clean and user-friendly (e.g., `19.2` instead of `19.2000000001`).

## 3. Data Flow

1.  **Submit**: POST request with JSON payload -> Validation -> Scoring Service -> Save to DB -> Return JSON response.
2.  **Fetch**: GET request with Provider ID -> Lookup in DB -> Return JSON response or 404 Error.
