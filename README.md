## Simple Blog API

This project is a high-performance Blog API built with FastAPI. It demonstrates modern backend architecture, focusing on clean separation of concerns, secure authentication practices, and professional API design.

### The Tech Stack

-	**Framework:** FastAPI (Asynchronous)
-	**Database:** SQLite
-   **ORM:** SQLModel (SQLAlchemy + Pydantic)
-	**Auth:** JWT with OAuth2
-	**Validation:** Pydantic (Data validation and settings management)
-	**Environment:** Python 3.14 (Virtual Environment)

### Architecture & Design Decisions

I designed this application with scalability and maintainability as the primary goals.

1. Separation of Concerns
To ensure the codebase remains manageable as it grows, I separated the application into 3 main directories:
-	`core`: Houses security, JWT logic, and configuration.
-	`models`: Centralized schema definitions for users and posts.
-	`routers`: Decoupled endpoints to keep route logic clean.

2. Secure Authentication
I implemented standard OAuth2 Password Bearer flow with JWT.
-	Tokens are stateless, allowing the API to scale horizontally without server-side session overhead.
-	The application enforces token-based security on protected routes using FastAPI's dependency injection system.

3. Asynchronous Operations
By using async/await throughout the stack—from database sessions to route handlers—the API is optimized for high concurrency, ensuring that the server remains responsive even under load.

### Key Features
-	User Authentication: Secure login and JWT-based identity verification.
-	CRUD Operations: Full Create, Read, Update, and Delete functionality for blog posts.
-	Relationship Management: Every post is linked to an author via a secure author_id retrieved directly from the validated JWT.
-	Standardized Documentation: Automatically generated Swagger (/docs) and ReDoc (/redoc) for seamless API testing and integration.

### Installation Guide

Prerequisites
-	Python 3.11+
-	pip (Python package installer)

Once you have cloned the repository, you can follow the following steps to get the project up and running:

1.	Create virtual environment:
        ```
            python -m venv venv
        ```
2.	Activate the environment:

    -   On macOS/Linux:
            ```
            source venv/bin/activate
            ```
    
    -   On windows:
            ```
            venv\Scripts\activate
            ```
    
3.  Install the dependecies:
        ```
        pip install -e .
        ```

4.  Copy the `.env.example` file to `.env` and update the values as per your need

5.  Run the server:
        ```
        uvicorn app.main:app --reload
        ```

The server should now be running on `http://localhost:8000` and the API documentation should be available at `http://localhost:8000/docs`.
