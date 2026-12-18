from fastapi import FastAPI
from app.database.connection import engine

app = FastAPI(
    title="Stock Monitor",
    description="Система мониторинга фондового рынка",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "application": "Stock Monitor",
        "status": "running"
    }


@app.get("/database")
def database_status():
    try:
        with engine.connect():
            return {
                "database": "SQLite",
                "status": "connected"
            }
    except Exception as error:
        return {
            "database": "SQLite",
            "status": "error",
            "message": str(error)
        }
