
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.models.cluster import Cluster
from app.schemas.cluster import ClusterCreate, ClusterResponse, ClusterUpdate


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

    try:
        db.add(registered_cluster)
        db.commit()
        db.refresh(registered_cluster)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A cluster with this name already exists.",
        )

    return registered_cluster


@router.get(
    "",
    response_model=list[ClusterResponse],
)
def list_clusters(db: Session = Depends(get_db)):
    statement = select(Cluster)
    return db.scalars(statement).all()


@router.get(
    "/{cluster_id}",
    response_model=ClusterResponse,
)
def get_cluster(
    cluster_id: UUID,
    db: Session = Depends(get_db),
):
    cluster = db.get(Cluster, cluster_id)

    if cluster is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cluster not found.",
        )

    return cluster

@router.patch(
    "/{cluster_id}",
    response_model=ClusterResponse,
)
def update_cluster(
    cluster_id: UUID,
    updates: ClusterUpdate,
    db: Session = Depends(get_db),
):
    cluster = db.get(Cluster, cluster_id)

    if cluster is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cluster not found.",
        )

    update_data = updates.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(cluster, field, value)

    try:
        db.commit()
        db.refresh(cluster)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A cluster with this name already exists.",
        )

    return cluster
