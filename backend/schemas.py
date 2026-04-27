from pydantic import BaseModel
from datetime import date

class MovimientoCreate(BaseModel):
    fecha: date
    monto: float
    tipo: str
    categoria: str
    descripcion: str | None = None

class MovimientoResponse(MovimientoCreate):
    id: int

    class Config:
        from_attributes = True