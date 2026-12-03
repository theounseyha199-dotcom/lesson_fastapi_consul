import httpx
from fastapi import HTTPException

CONSUL_URL = "http://localhost:8500"


def discover_service(name: str):

    # Ask Consul for instances whose health checks are passing.
    response = httpx.get(
        f"{CONSUL_URL}/v1/health/service/{name}",
        params={"passing": "true"},
        timeout=5
    )

    response.raise_for_status()

    instances = response.json()

    # An empty result is valid JSON, but there is no instance to call.
    if not instances:
        raise HTTPException(
            status_code=503,
            detail="Service unavailable"
        )

    # Select the first healthy instance and build its base URL for the caller.
    service = instances[0]["Service"]

    address = service["Address"]
    port = service["Port"]

    return f"http://{address}:{port}"