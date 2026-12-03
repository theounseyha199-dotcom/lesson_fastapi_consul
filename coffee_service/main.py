from fastapi import FastAPI
from registry import create_lifespan

app = FastAPI(
    title="Coffee Service",
    # Register under the name the order service uses for discovery.
    lifespan=create_lifespan(
        "coffee-service", 8000
    )
)


# Consul periodically calls this route to check that the app responds.
@app.get("/health")
def health():
    return {"status": "UP"}


@app.get("/api/coffees")
def get_coffees():
    # FastAPI serializes this list as the JSON menu consumed by the order service.
    return [
        {
            "id": 1,
            "name": "Latte",
            "price": 2.5
        },
        {
            "id": 2,
            "name": "Mocha",
            "price": 3.0
        }
    ]