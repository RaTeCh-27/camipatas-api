import os

os.environ.setdefault("DATABASE_URL", "sqlite://")

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.db import Base, get_db
from app.main import app

# Base de pruebas: SQLite en memoria (vive solo mientras corren los tests)
engine_test = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
SessionTest = sessionmaker(engine_test)


@pytest.fixture
def client():
    Base.metadata.create_all(engine_test)   # crea tablas vacías

    def get_db_test():
        db = SessionTest()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = get_db_test   # el truco del ticket
    yield TestClient(app)                            # acá corre el test
    app.dependency_overrides.clear()
    Base.metadata.drop_all(engine_test)              # borra todo: cada test arranca limpio