
from fastapi import FastAPI, Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from typing import List
import schemas
import repository
import services
from database import get_db 
import models


app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    service = services.AuthService(repository.UsuarioRepository(db))
    return service.obtener_usuario_actual(token)


@app.get("/", description="JOEL CANELA AQUINO")
def root():
    return "Pagina Principal"


@app.post("/categoria", status_code=201)
def crear_categoria(datos: schemas.CategoriaCreate, db: Session= Depends(get_db)):

    service = services.CategoriaService(repository.CategoriaRepository(db))
    return service.crear_categoria(datos.nombre, datos.descripcion)


@app.get("/categorias", status_code=200)
def obtener_categorias(db: Session = Depends(get_db), usuario = Depends(get_current_user)): 

    service = services.CategoriaService(repository.CategoriaRepository(db))
    return service.listar_categorias()


@app.post("/productos", status_code=201)
def crear_producto(datos: schemas.ProductoCreate, db: Session = Depends(get_db)): 

    service = services.ProductoService(repository.ProductoRepository(db))
    return service.crear_producto(datos.nombre, datos.precio, datos.stock, datos.categoria_id)


@app.get("/productos", status_code=200)
def obtener_productos(db: Session = Depends(get_db), usuario = Depends(get_current_user)):

    service = services.ProductoService(repository.ProductoRepository(db))
    return service.listar_productos()

@app.get("/producto/{id_producto}", status_code=200)
def obtener_producto_id(id_producto: int, db: Session = Depends(get_db), usuario = Depends(get_current_user)):

    service = services.ProductoService(repository.ProductoRepository(db))
    return service.obtener_producto(id_producto)

@app.put("/producto/{id_producto}/stock", status_code=200)
def actualizar_stock_product(id_producto: int, stock: schemas.ProductoStock, db: Session = Depends(get_db)):

    service = services.ProductoService(repository.ProductoRepository(db))
    return service.actualizar_stock(id_producto, stock.stock)

@app.delete("/productos/{producto_id}", status_code=204)
def eliminar_producto(producto_id: int, db: Session = Depends(get_db)): 

    service = services.ProductoService(repository.ProductoRepository(db))
    service.eliminar_producto(producto_id)
    return None

@app.get("/productos/stock-bajo/{minimo}", status_code=200)
def obtener_producto_por_minimo(minimo: int, db: Session = Depends(get_db)):

    service = services.ProductoService(repository.ProductoRepository(db))
    return service.productos_stock_bajo(minimo)

@app.post("/auth/registro", status_code=201, response_model=schemas.UsuarioResponse)
def registro(datos: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    service = services.AuthService(repository.UsuarioRepository(db))
    return service.registrar(datos.email, datos.password)

@app.post("/auth/login")
def login(datos: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    service = services.AuthService(repository.UsuarioRepository(db))
    return service.login(datos.email, datos.password)

@app.get("/auth/me")
def me(usuario = Depends(get_current_user)):
    return usuario