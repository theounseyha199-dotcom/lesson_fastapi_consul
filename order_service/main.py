import httpx

from fastapi import FastAPI, HTTPException
from registry import create_lifespan
from .discovery import discover_service

app = FastAPI(
    title="Order Service",
    # Register the order API as its own service on port 8001.
    lifespan=create_lifespan(
        "order-service", 8001
    )
)


# This probe checks the order API itself, independently of the coffee API.
@app.get("/health")
def health():
    return {"status": "UP"}


@app.get("/api/orders/coffees")
def get_coffees():

    try:
        # Look up a healthy coffee instance for this request.
        url = discover_service("coffee-service")

        # Fetch the menu from the discovered instance and forward its JSON.
        response = httpx.get(
            f"{url}/api/coffees",
            timeout=5
        )

        response.raise_for_status()

        return response.json()

    # Report a failed Consul or coffee API request as temporarily unavailable.
    except httpx.HTTPError:
        raise HTTPException(
            status_code=503,
            detail="Upstream service unavailable"
        )