import httpx
from contextlib import asynccontextmanager

CONSUL_URL = "http://localhost:8500"


def create_lifespan(name: str, port: int):

    # FastAPI runs the code before yield on startup and resumes it on shutdown.
    @asynccontextmanager
    async def lifespan(app):

        # Keep a distinct registration for each service name and port.
        service_id = f"{name}-{port}"

        async with httpx.AsyncClient(timeout=5) as client:

            # Send this instance's address and health-check settings to the Consul agent.
            response = await client.put(
                f"{CONSUL_URL}/v1/agent/service/register",
                json={
                    "ID": service_id,
                    "Name": name,
                    # The order service runs on this host and calls this address.
                    "Address": "127.0.0.1",
                    "Port": port,
                    "Check": {
                        # Docker Desktop resolves this hostname to the machine running FastAPI.
                        "HTTP": f"http://host.docker.internal:{port}/health",
                        # Probe every ten seconds and allow five seconds for each response.
                        "Interval": "10s",
                        "Timeout": "5s",
                        # A minute in critical state makes the instance eligible for removal.
                        "DeregisterCriticalServiceAfter": "1m"
                    }
                }
            )

            # Fail startup if Consul rejects the registration.
            response.raise_for_status()

            try:
                yield
            finally:
                # On graceful shutdown, remove the same instance ID from Consul.
                response = await client.put(
                    f"{CONSUL_URL}/v1/agent/service/deregister/"
                    f"{service_id}"
                )
                response.raise_for_status()

    return lifespan