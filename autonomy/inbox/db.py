from datetime import datetime

from sqlalchemy import DateTime, Integer, JSON, String, Text, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker


class Base(DeclarativeBase):
    pass


class InboxEventRow(Base):
    __tablename__ = "autonomy_inbox_events"

    # Monotonic cursor; assigned only by the receiving server.
    sequence: Mapped[int] = mapped_column(Integer, primary_key=True,
                                          autoincrement=True)

    # Kernel-generated UUID.  Unique gives durable idempotency.
    notice_id: Mapped[str] = mapped_column(String(128), unique=True,
                                           nullable=False, index=True)

    username: Mapped[str] = mapped_column(String(128), nullable=False,
                                          index=True)
    text: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    received_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=datetime.utcnow
    )

    source: Mapped[str] = mapped_column(
        String(128), nullable=False, default="autonomous_arachne"
    )
    metadata_json: Mapped[dict] = mapped_column(JSON, nullable=False,
                                                default=dict)

class SyncStateRow(Base):
    __tablename__ = "autonomy_inbox_sync_state"

    client_id: Mapped[str] = mapped_column(String(128), primary_key=True)
    last_sequence: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )


class ImportedInboxEventRow(Base):
    __tablename__ = "autonomy_inbox_imported_events"

    notice_id: Mapped[str] = mapped_column(String(128), primary_key=True)
    sequence: Mapped[int] = mapped_column(Integer, nullable=False, index=True)
    memory_id: Mapped[str] = mapped_column(String(256), nullable=False)
    imported_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=datetime.utcnow
    )

def make_inbox_session_factory(database_url):
    engine = create_engine(database_url, future=True)
    Base.metadata.create_all(engine)
    return sessionmaker(bind=engine, expire_on_commit=False, future=True)
