from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from typing import List
from datetime import date

import models
import schemas
from database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Backend Control de Gastos")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/movimientos", response_model=schemas.MovimientoResponse)
def crear_movimiento(
    movimiento: schemas.MovimientoCreate,
    db: Session = Depends(get_db)
):
    nuevo = models.Movimiento(**movimiento.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

@app.get("/movimientos", response_model=List[schemas.MovimientoResponse])
def listar_movimientos(db: Session = Depends(get_db)):
    return db.query(models.Movimiento).all()

@app.get("/movimientos/mes", response_model=List[schemas.MovimientoResponse])
def movimientos_por_mes(anio: int, mes: int, db: Session = Depends(get_db)):
    return db.query(models.Movimiento).filter(
        models.Movimiento.fecha >= date(anio, mes, 1),
        models.Movimiento.fecha < date(anio, mes + 1, 1)
    ).all()
# =====================
# Editar movimiento
# =====================
@app.put("/movimientos/{mov_id}", response_model=schemas.MovimientoResponse)
def editar_movimiento(
    mov_id: int,
    movimiento: schemas.MovimientoCreate,
    db: Session = Depends(get_db)
):
    mov = db.query(models.Movimiento).filter(models.Movimiento.id == mov_id).first()

    if mov is None:
        return {"error": "Movimiento no encontrado"}

    mov.fecha = movimiento.fecha
    mov.monto = movimiento.monto
    mov.tipo = movimiento.tipo
    mov.categoria = movimiento.categoria
    mov.descripcion = movimiento.descripcion

    db.commit()
    db.refresh(mov)
    return mov


# =====================
# Borrar movimiento
# =====================
@app.delete("/movimientos/{mov_id}")
def borrar_movimiento(mov_id: int, db: Session = Depends(get_db)):
    mov = db.query(models.Movimiento).filter(models.Movimiento.id == mov_id).first()

    if mov is None:
        return {"error": "Movimiento no encontrado"}

    db.delete(mov)
    db.commit()
    return {"ok": True}