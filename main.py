from fastapi import FastAPI, HTTPException, status

app = FastAPI(
    title="DetailOps API",
    description="Backend for automotive detailing business management.",
    version="0.1.0",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


services = [
    {"id": 1, "name": "Exterior Wash", "price": 30},
    {"id": 2, "name": "Interior Cleaning", "price": 120},
    {"id": 3, "name": "Polishing", "price": 250},
]


@app.get("/services/{service_id}")
def get_service(service_id: int) -> dict[str, int | str]:
    for service in services:
        if service["id"] == service_id:
            return service

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, detail="Service not found"
    )


@app.get("/services")
def get_services() -> list[dict[str, int | str]]:
    return services
