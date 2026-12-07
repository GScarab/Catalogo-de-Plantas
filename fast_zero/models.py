from datetime import datetime

from sqlalchemy import func
from sqlalchemy.orm import Mapped, mapped_column, registry

table_registry = registry()


@table_registry.mapped_as_dataclass()
class Planta:
    __tablename__ = 'plantas'

    id: Mapped[int] = mapped_column(
        init=False,
        primary_key=True,
    )
    nome: Mapped[str]
    especie: Mapped[str]
    frequencia_rega: Mapped[str]
    local: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(
        init=False,
        server_default=func.now(),
    )
