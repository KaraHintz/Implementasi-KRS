from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Default SQLite, bisa diganti PostgreSQL:
# contoh: postgresql+psycopg2://user:password@localhost/dbname
DATABASE_URL = "sqlite:///./krs.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    from contextlib import contextmanager

    @contextmanager
    def _session_scope():
        db = SessionLocal()
        try:
            yield db
        finally:
            db.close()

    return _session_scope()

# Untuk membuat tabel saat dijalankan sebagai script:
if __name__ == "__main__":
    from . import models  # noqa: F401
    Base.metadata.create_all(bind=engine)
    print("Tabel berhasil dibuat.")
