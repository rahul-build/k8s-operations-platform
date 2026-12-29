
from datetime import datetime, timezone
from uuid import UUID, uuid4

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    String,
    UniqueConstraint,
    Uuid,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database.session import Base


class Cluster(Base):
    __tablename__ = "clusters"

    __table_args__ = (
        UniqueConstraint(
            "name",
            name="uq_clusters_name",
        ),
        CheckConstraint(
            "environment IN ('dev', 'staging', 'production')",
            name="ck_clusters_environment",
        ),
        CheckConstraint(
            "provider IN ('kind', 'eks')",
            name="ck_clusters_provider",
        ),
        CheckConstraint(
            "status IN ('unknown', 'healthy', 'unhealthy')",
            name="ck_clusters_status",
        ),
    )

    id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid4,
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    environment: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    provider: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    region: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="unknown",
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )
