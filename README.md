# Service Provider Quality Evaluation System (SPQES)

> **Assessment Submission**  
> This repository contains the backend implementation for the Service Provider Quality Evaluation System.

## 📖 About The Project

This is a backend system built with **FastAPI** (Python) designed to assess the quality of service providers. It takes various raw inputs—like experience, client ratings, and project history—and processes them through a predefined scoring algorithm to produce a **Quality Score (0-100)** and a **Category (Low/Medium/High)**.

I designed this system to be **modular**, **reliable**, and **easy to test**, ensuring that invalid data is rejected and valid data is scored consistently.

---

## 💡 How It Works (Simple Explanation)

Think of this system as a "Calculator" for professional quality.

1.  **Input**: The system receives raw data about a provider:
    *   *How long have they worked?* (Years of Experience)
    *   *What have they done?* (Completed Projects)
    *   *How good are they?* (Skill Level & Client Rating)
    *   *How complete is their profile?* (Profile Completeness)

2.  **Processing (The Logic)**:
    *   The system validates the data (e.g., ratings must be between 0 and 5).
    *   It applies specific rules to calculate points for each category.
    *   **Example**: If you have >8 years of experience, you get the max 25 points for that section.
    *   It sums up the points to get a total out of 100.

3.  **Output**:
    *   **Score**: A number (e.g., 85.5)
    *   **Category**: A label ("High Quality")
    *   **Breakdown**: A detailed list showing exactly where the points came from.

---

## 🛠️ Tech Stack & Design Choices

*   **FastAPI**: For building a high-performance, easy-to-use API.
*   **Pydantic**: To strictly validate data before it even reaches the logic (prevents bugs).
*   **Layered Architecture**:
    *   `schemas.py`: Defines what the data looks like.
    *   `services.py`: Contains the "brain" (scoring logic).
    *   `main.py`: Connects everything to the web.
*   **Testing**: Includes unit tests to verify the math is correct.

---

## 📂 Project Structure

*   `app/`: Main source code.
    *   `main.py`: The API endpoints (`/submit`, `/fetch`).
    *   `services.py`: The scoring logic implementation.
    *   `schemas.py`: Data validation models.
*   `docs/`: **Detailed Documentation** (Check these for the assessment requirements!).
    *   `architecture_and_design.md`: System design, edge cases, and flow diagrams.
    *   `interview_guide.md`: A summary of how to explain this code.
    *   `schema.sql`: SQL Database design.
    *   `nosql_structure.json`: NoSQL document structure.
*   `tests/`: Automated tests to ensure reliability.

---

## 🚀 How to Run Locally

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Start the Server**:
    ```bash
    uvicorn app.main:app --reload
    ```
    *   The API will be running at `http://127.0.0.1:8000`.
    *   **Interactive Docs**: Go to `http://127.0.0.1:8000/docs` to try it out directly in your browser.

3.  **Run Tests**:
    ```bash
    pytest tests/test_main.py
    ```

---

## 📝 Example Usage

**Request (POST /submit):**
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

**Response:**
```json
{
  "provider_id": "123",
  "quality_score": 82.5,
  "quality_category": "High",
  "breakdown": {
    "experience_score": 20.0,
    "projects_score": 10.0,
    "skill_score": 15.0,
    "rating_score": 18.0,
    "profile_score": 9.0
  }
}
```
