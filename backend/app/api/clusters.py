from fastapi import APIRouter, Depends, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.models.cluster import Cluster
from app.schemas.cluster import ClusterCreate, ClusterResponse


router = APIRouter(
    prefix="/api/v1/clusters",
    tags=["Clusters"],
)


@router.post(
    "",
    response_model=ClusterResponse,
    status_code=status.HTTP_201_CREATED,
)
def register_cluster(
    cluster: ClusterCreate,
    db: Session = Depends(get_db),
):
    registered_cluster = Cluster(**cluster.model_dump())

    db.add(registered_cluster)
    db.commit()
    db.refresh(registered_cluster)

    return registered_cluster


@router.get(
    "",
    response_model=list[ClusterResponse],
)
def list_clusters(db: Session = Depends(get_db)):
    statement = select(Cluster)

    clusters = db.scalars(statement).all()

    return clusters