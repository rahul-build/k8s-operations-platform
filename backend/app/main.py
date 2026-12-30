from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from app.api.clusters import router as clusters_router
from app.database.session import engine
from app.metrics import PrometheusMetricsMiddleware, metrics_app


app = FastAPI(
    title="Kubernetes Operations Platform",
    description="Multi-Cluster Kubernetes Operations and Automation Platform",
    version="1.0.0",
)
app.add_middleware(PrometheusMetricsMiddleware)
app.mount("/metrics", metrics_app)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


@app.get("/health/live", tags=["Health"])
async def liveness_check():
    return {"status": "alive"}


@app.get("/health/ready", tags=["Health"])
async def readiness_check():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    return {"status": "ready"}


app.include_router(clusters_router)