from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Cliente
from app.schemas import ClienteCreate, ClienteRead

app = FastAPI(title="Camipatas API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/clientes", response_model=ClienteRead, status_code=201)
def crear_cliente(cliente: ClienteCreate, db: Session = Depends(get_db)):
    nuevo = Cliente(**cliente.model_dump())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo
