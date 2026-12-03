from fastapi import FastAPI

# Uvicorn imports a package module. Running this file directly uses a local import.
if __package__:
    from .config import settings
else:
    from config import settings

app = FastAPI(
    title=settings.app_name,
    debug=settings.debug
)

# Running the file directly prints the validated settings for the demo.
if __name__ == "__main__":
    print(settings.model_dump())
