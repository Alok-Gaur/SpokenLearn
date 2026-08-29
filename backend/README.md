# Project Setup & Development Guide

This guide explains how to set up and run the project locally.

## Prerequisites

Make sure you have the following installed:

* **Python**
* **uv** — Python package and project manager
* **Git**

---

## 1. Clone the Repository

Clone the project and navigate into the project directory:

```bash
git clone https://github.com/Alok-Gaur/SpokenLearn.git
cd backend
```

---

## 2. Configure Environment Variables

The project includes an example environment file.

Copy the example file to create your local environment configuration:

```bash
cp .env.example .env
```

> On Windows PowerShell, you can use:
>
> ```powershell
> Copy-Item .env.example .env
> ```

Open the `.env` file and update the values according to your local environment.

**Do not commit your `.env` file to version control.**

---

## 3. Set Up the Python Project with `uv`

From the project root, run:

```bash
uv sync
```

This will create the project's virtual environment and install the required dependencies.

---

## 4. Navigate to the Backend

Move into the backend directory:

```bash
cd backend
```

---

## 5. Activate the Python Virtual Environment

If the virtual environment was created by `uv`, activate it using:

### macOS / Linux

```bash
source .venv/bin/activate
```

### Windows

```powershell
.venv\Scripts\activate
```

You should now see the virtual environment name in your terminal.

---

## 6. Apply Database Migrations

Before starting the application, apply the existing Alembic migrations:

```bash
alembic upgrade head
```

This will bring your local database schema up to date with the latest migration.

---

## 7. Start the FastAPI Server

From the `backend` directory, start the development server with:

```bash
uvicorn main:app --reload
```

The `--reload` option automatically restarts the server whenever you make changes to the source code.

Once the server starts, you should see output similar to:

```text
INFO:     Uvicorn running on http://127.0.0.1:8000
```

The API will then be available at:

```text
http://127.0.0.1:8000
```

---

## 8. API Documentation

FastAPI automatically provides interactive API documentation.

### Swagger UI

Open:

```text
http://127.0.0.1:8000/docs
```

### ReDoc

Open:

```text
http://127.0.0.1:8000/redoc
```

---

## Quick Start

For subsequent runs, once the project has already been configured, you can start the backend with:

```bash
cd backend
source .venv/bin/activate
alembic upgrade head
uvicorn main:app --reload
```

For Windows:

```powershell
cd backend
.venv\Scripts\activate
alembic upgrade head
uvicorn main:app --reload
```

---

## Project Workflow

The typical development workflow is:

```text
Clone repository
      ↓
Copy .env.example → .env
      ↓
uv sync
      ↓
cd backend
      ↓
Activate virtual environment
      ↓
alembic upgrade head
      ↓
uvicorn main:app --reload
      ↓
Open /docs
```

## Notes

* Keep secrets and local configuration in `.env`.
* Do not commit `.env` to Git.
* Run `alembic upgrade head` whenever new database migrations are added.
* Keep the Uvicorn `--reload` option enabled during local development.
* For production deployment, use an appropriate production server configuration instead of the development setup described above.
