from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# ⚠️ CAMBIÁ TU_PASSWORD POR TU CONTRASEÑA REAL
SQLALCHEMY_DATABASE_URL = (
    "postgresql://postgres:postgres@localhost:5432/control_gastos"
)

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()