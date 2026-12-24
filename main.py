from fastapi import FastAPI

app = FastAPI(
    title="DetailOps API",
    description="Backend for automotive detailing business management.",
    version="0.1.0",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
