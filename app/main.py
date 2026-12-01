from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Cliente
from app.schemas import ClienteCreate, ClienteRead
from fastapi import FastAPI
from sqlalchemy import select
from fastapi import HTTPException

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


@app.get("/clientes", response_model=list[ClienteRead])
def listar_clientes(db: Session = Depends(get_db)):
    consulta = select(Cliente).where(Cliente.activo)
    return db.scalars(consulta).all()


@app.get("/clientes/{cliente_id}", response_model=ClienteRead)
def obtener_cliente(cliente_id: int, db: Session = Depends(get_db)):
    cliente = db.get(Cliente, cliente_id)
    if cliente is None:
        raise HTTPException(
            status_code=404, detail=f"No se encontro el cliente con id {cliente_id}"
        )
    return cliente
