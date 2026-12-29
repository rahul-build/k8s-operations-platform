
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


def test_reject_duplicate_cluster_name():
    payload = {
        "name": "dev-cluster",
        "environment": "dev",
        "provider": "kind",
        "region": None,
    }

    first_response = client.post("/api/v1/clusters", json=payload)
    second_response = client.post("/api/v1/clusters", json=payload)

    assert first_response.status_code == 201
    assert second_response.status_code == 409
    assert second_response.json()["detail"] == (
        "A cluster with this name already exists."
    )

def test_get_cluster_by_id():
    payload = {
        "name": "dev-cluster",
        "environment": "dev",
        "provider": "kind",
        "region": None,
    }

    create_response = client.post("/api/v1/clusters", json=payload)

    cluster_id = create_response.json()["id"]

    response = client.get(f"/api/v1/clusters/{cluster_id}")

    assert response.status_code == 200
    assert response.json()["id"] == cluster_id
    assert response.json()["name"] == "dev-cluster"


def test_get_nonexistent_cluster():
    from uuid import uuid4

    response = client.get(f"/api/v1/clusters/{uuid4()}")

    assert response.status_code == 404
    assert response.json()["detail"] == "Cluster not found."

def test_update_cluster_environment():
    payload = {
        "name": "dev-cluster",
        "environment": "dev",
        "provider": "kind",
        "region": None,
    }

    create_response = client.post("/api/v1/clusters", json=payload)
    cluster_id = create_response.json()["id"]

    response = client.patch(
        f"/api/v1/clusters/{cluster_id}",
        json={"environment": "staging"},
    )

    assert response.status_code == 200
    assert response.json()["environment"] == "staging"
    assert response.json()["name"] == "dev-cluster"


def test_update_nonexistent_cluster():
    from uuid import uuid4

    response = client.patch(
        f"/api/v1/clusters/{uuid4()}",
        json={"environment": "staging"},
    )

    assert response.status_code == 404


def test_reject_duplicate_name_during_update():
    first = {
        "name": "dev-cluster",
        "environment": "dev",
        "provider": "kind",
        "region": None,
    }

    second = {
        "name": "staging-cluster",
        "environment": "staging",
        "provider": "kind",
        "region": None,
    }

    first_response = client.post("/api/v1/clusters", json=first)
    second_response = client.post("/api/v1/clusters", json=second)

    second_id = second_response.json()["id"]

    response = client.patch(
        f"/api/v1/clusters/{second_id}",
        json={"name": "dev-cluster"},
    )

    assert response.status_code == 409
    assert response.json()["detail"] == (
        "A cluster with this name already exists."
    )
