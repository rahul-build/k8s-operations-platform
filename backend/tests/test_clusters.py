from fastapi.testclient import TestClient
from sqlalchemy import create_engine, delete
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database.dependencies import get_db
from app.database.session import Base
from app.models.cluster import Cluster


# Isolated test database
test_engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(
    bind=test_engine,
    autoflush=False,
    autocommit=False,
)

Base.metadata.create_all(bind=test_engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


def setup_function():
    with TestingSessionLocal() as db:
        db.execute(delete(Cluster))
        db.commit()


def test_register_cluster():
    payload = {
        "name": "dev-cluster",
        "environment": "dev",
        "provider": "kind",
        "region": None,
    }

    response = client.post("/api/v1/clusters", json=payload)

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "dev-cluster"
    assert data["environment"] == "dev"
    assert data["provider"] == "kind"
    assert data["status"] == "unknown"
    assert data["id"] is not None


def test_list_clusters():
    payload = {
        "name": "dev-cluster",
        "environment": "dev",
        "provider": "kind",
        "region": None,
    }

    client.post("/api/v1/clusters", json=payload)

    response = client.get("/api/v1/clusters")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "dev-cluster"


def test_reject_invalid_environment():
    payload = {
        "name": "invalid-cluster",
        "environment": "development",
        "provider": "kind",
        "region": None,
    }

    response = client.post("/api/v1/clusters", json=payload)

    assert response.status_code == 422