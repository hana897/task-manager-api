# 🚀 TaskStream API - Modern Task Management Backend

TaskStream is a high-performance, production-ready REST API built with **FastAPI** and **SQLAlchemy**. It follows industry-standard architectural patterns, providing a robust backend for task management applications.

## ✨ Technical Highlights

-   **FastAPI Framework**: Leverages asynchronous Python for high-concurrency and performance.
-   **Robust Data Validation**: Uses **Pydantic** schemas for strict request/response validation and automatic documentation.
-   **ORM Architecture**: Implements **SQLAlchemy 2.0** for sophisticated database abstraction and clean CRUD logic.
-   **Automated Documentation**: Self-documenting API with **Swagger UI** and **ReDoc** integration.
-   **Modular Design**: Clean separation of concerns between models, schemas, database configuration, and business logic.
-   **High-Performance Networking**: Integrated with `uvloop` for optimized event loop performance on Linux/Unix systems.

## 🛠️ Tech Stack

-   **Backend**: Python 3.10+
-   **Framework**: FastAPI
-   **Database**: SQLite (Development)
-   **ORM**: SQLAlchemy
-   **Server**: Uvicorn with uvloop
-   **Validation**: Pydantic v2

## 📋 API Overview

| Method | Endpoint | Functionality |
| :--- | :--- | :--- |
| `GET` | `/tasks` | Retrieve all tasks (paginated) |
| `GET` | `/tasks/{id}` | Fetch a specific task by ID |
| `POST` | `/tasks` | Create a new task with validation |
| `PUT` | `/tasks/{id}` | Update task details or completion status |
| `DELETE` | `/tasks/{id}` | Remove a task from the database |

## 🚀 Quick Start

1.  **Clone the Repository**:
    ```bash
    git clone https://github.com/hana897/task-manager-api.git
    cd task-manager-api
    ```

2.  **Set up the Environment** (using `uv` or `venv`):
    ```bash
    uv venv
    source .venv/bin/activate.fish  # For fish shell
    uv pip install -r requirements.txt
    ```

3.  **Launch the API**:
    ```bash
    uvicorn main:app --reload
    ```

4.  **Interactive Docs**:
    Navigate to [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to explore the interactive API dashboard.

## 📁 Project Structure

```text
├── main.py        # API routes & app initialization
├── models.py      # SQLAlchemy database models
├── schemas.py     # Pydantic data validation models
├── crud.py        # Business logic & database operations
├── database.py    # Database connection & session management
└── README.md      # Professional documentation
```

---
*Developed as a portfolio project to demonstrate mastery of modern Python backend development.*
