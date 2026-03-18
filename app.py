"""
IDOR (Insecure Direct Object Reference) demo — Python/FastAPI.

Layered architecture:
- Routes (`routes/*`) map HTTP to service calls.
- Services (`services/*`) hold business logic, including the subtle IDOR.
- Repositories (`repositories/*`) talk to the database.

Vulnerable: GET /documents/{id} returns any document by ID without checking ownership.
Safe: GET /documents/{id}/safe returns document only if X-User-Id matches owner_id.
"""

from fastapi import FastAPI

from db import lifespan
from routes import documents, users

app = FastAPI(
    title="IDOR Vulnerable API",
    lifespan=lifespan,
)


@app.get("/")
def root() -> dict:
    return {
        "message": "IDOR demo API",
        "endpoints": [
            "GET /users — list users",
            "GET /documents/{id} — VULNERABLE: fetch document by ID (no ownership check)",
            "GET /documents/{id}/safe — safe: fetch document only if X-User-Id matches owner",
        ],
        "hint": "Send X-User-Id header to simulate logged-in user (e.g. 1). Try fetching document 2 or 3 as user 1.",
    }


app.include_router(users.router)
app.include_router(documents.router)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=3002)
