from fastapi import FastAPI

from src.utils import get_external_ip


app = FastAPI(
    title = "Demo Personal Income Tax API",
    version = "1.0.0"
)

@app.get("/")
def health_check():
    """ Server Health Check
    """
    return {
        "status": "healthy",
        "message": "PIT Server is running",
        "docs": f"Open Swagger at http://{get_external_ip()}:8000/docs"
    }
