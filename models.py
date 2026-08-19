from sqlalchemy import Column, Integer, String, Numeric, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from database import Base, engine


class CategoriaModel(Base):
    __tablename__ = "categorias"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre = Column(String(50), nullable=False)
    descripcion = Column(String(150))

    productos = relationship("ProductoModel", back_populates="categoria", cascade="all, delete-orphan")


class ProductoModel(Base):
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre = Column(String(50), nullable=False)
    precio = Column(Numeric(10, 2))
    stock = Column(Integer)
    categoria_id = Column(Integer, ForeignKey("categorias.id"))

    categoria = relationship("CategoriaModel", back_populates="productos")


class UsuarioModel(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String(50), unique=True)
    password_hash = Column(String(305), nullable=False)
    is_active = Column(Boolean, default=True)


Base.metadata.create_all(bind=engine)