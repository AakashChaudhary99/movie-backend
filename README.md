# MovieExplorer Backend

This is the backend server for the MovieExplorer platform, built using Python's **FastAPI** framework and **SQLModel** (SQLAlchemy + Pydantic) for database access, using a lightweight **SQLite** database.

---

## Features

- **FastAPI Endpoints**: Fast and fully typed API paths.
- **SQLite Database**: Self-contained file database (`movies.db`).
- **Database-Level Filtering**:
  - Filter movies dynamically by `genre`, `director`, `release_year`, `actor`, or a general text `search`.
  - Filter actors by the `movie` titles or `genre` names they acted in.
- **Interactive Documentation**: Swagger OpenAPI UI available on `/docs`.
- **API Test Suite**: Integration tests utilizing `pytest` and `httpx`.

---

## Local Setup

### Prerequisites
- Python 3.10 or higher installed.

### 1. Clone the Repository and Navigate to Folder
Clone the project repository and move into the backend workspace directory:
```bash
git clone <repository-url>
cd MovieExplorer/movie-backend
```

### 2. Set Up Virtual Environment
Create and activate a Python virtual environment to manage dependencies in isolation:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# Windows (CMD):
.\venv\Scripts\activate.bat
# Linux/macOS:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Seed the Database
If no data present in movies.db then populate the SQLite database (`movies.db`) with mock data:
```bash
python -m app.seed.seed
```

### 5. Start the Application
Run the FastAPI development server with hot-reload enabled:
```bash
uvicorn app.main:app --reload
```
The server will start on [http://localhost:8000](http://localhost:8000). You can explore the interactive API documentation at [http://localhost:8000/docs](http://localhost:8000/docs).

### 6. Run the Test Suite
Run the backend integration tests using `pytest`:
```bash
python -m pytest app/tests/
```

---

## Running with Docker

### 1. Build the Docker Image
```bash
docker build -t movie-backend .
```

### 2. Run the Docker Container
Map the container's port `8000` to your local machine:
```bash
docker run -p 8000:8000 movie-backend
```
The API and docs will be available on port `8000` in the container.
