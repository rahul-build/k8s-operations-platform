from datetime import datetime, timezone
from typing import Literal
from uuid import UUID, uuid4

from pydantic import BaseModel, ConfigDict, Field


ClusterEnvironment = Literal["dev", "staging", "production"]
ClusterProvider = Literal["kind", "eks"]
ClusterStatus = Literal["unknown", "healthy", "unhealthy"]


class ClusterCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    environment: ClusterEnvironment
    provider: ClusterProvider
    region: str | None = None


class ClusterResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID = Field(default_factory=uuid4)
    name: str
    environment: ClusterEnvironment
    provider: ClusterProvider
    region: str | None = None
    status: ClusterStatus = "unknown"
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )