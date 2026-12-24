# DetailOps

DetailOps is a backend API designed to streamline automotive detailing business operations, including customer management, vehicle records, service catalogs, orders, and appointment scheduling.

The project is under active development using Python and FastAPI.

## Tech Stack

- Python
- FastAPI
- Uvicorn
- uv

## Getting Started

Install dependencies:

```bash 
uv sync
```

Run the development server:

```bash
uv run uvicorn main:app --reload
```

## API Endpoints

| Method | Path      | Description  |
|--------|-----------|--------------|
| GET    | `/health` | Health check |