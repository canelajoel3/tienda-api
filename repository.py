from sqlalchemy.orm import Session 
from models import CategoriaModel, ProductoModel, UsuarioModel
from database import get_db

class CategoriaRepository:
    def __init__(self, db: Session): 
        self.db = db 


    def crear(self, nombre: str, descripcion: str) -> CategoriaModel: 
        
        nueva_categoria = CategoriaModel(nombre=nombre, descripcion=descripcion)
        self.db.add(nueva_categoria)
        self.db.commit()
        self.db.refresh(nueva_categoria)
        return nueva_categoria



    def obtener_todos(self) -> list[CategoriaModel]: 

        all_category = self.db.query(CategoriaModel).all()
        return all_category


    def obtener_por_id(self, id: int) -> CategoriaModel | None: 

        consult_category = self.db.query(CategoriaModel).filter(CategoriaModel.id == id).first()
        return consult_category


class ProductoRepository:
    def __init__(self, db: Session): 
        self.db = db 

    def crear(self, nombre: str, precio: float, stock: int, categoria_id: int) -> ProductoModel: 

        db_categoria = self.db.query(CategoriaModel).filter(CategoriaModel.id == categoria_id).first()
        
        nuevo_producto = ProductoModel(
                nombre = nombre,
                precio = precio,
                stock = stock,
                categoria_id = db_categoria.id
            )
        
        self.db.add(nuevo_producto)
        self.db.commit()
        self.db.refresh(nuevo_producto)
        
        return nuevo_producto
        

    def obtener_todos(self) -> list[ProductoModel]:

        all_product = self.db.query(ProductoModel).all()
        return all_product


    def obtener_por_id(self, id: int) -> list[ProductoModel]: 

        product = self.db.query(ProductoModel).filter(ProductoModel.id == id).first()
        return product


    def obtener_por_categoria(self, categoria_id: int)  -> list[ProductoModel]: 

        product_category = self.db.query(ProductoModel).filter(ProductoModel.categoria_id == categoria_id).all()
        return product_category


    def actualizar_stock(self, producto_id: int, nuevo_stock: int) -> ProductoModel: 

        consult_product = self.db.query(ProductoModel).filter(ProductoModel.id == producto_id).first()
        
        consult_product.stock = nuevo_stock
        self.db.commit()
        self.db.refresh(consult_product)
        
        return consult_product

    def eliminar(self, producto_id: int) -> bool: 

        consult_product = self.db.query(ProductoModel).filter(ProductoModel.id == producto_id).first()

        self.db.delete(consult_product)
        self.db.commit()

        return True


    def stock_bajo(self, minimo: int) -> list[ProductoModel]: 

        return self.db.query(ProductoModel).filter(ProductoModel.stock <= minimo).all()


class UsuarioRepository:
    def __init__(self, db: Session):
        self.db = db 

    def crear(self, email: str, password: str) -> UsuarioModel:
        nuevo_usuario = UsuarioModel(
            email = email,
            password_hash = password
        ) 
        self.db.add(nuevo_usuario)
        self.db.commit()
        self.db.refresh(nuevo_usuario)

        return nuevo_usuario

    def obtener_por_email(self, email: str) -> UsuarioModel | None:
        consul_email = self.db.query(UsuarioModel).filter(UsuarioModel.email == email).first()
        return consul_email

    def obtener_por_id(self, id: id) -> UsuarioModel | None:
            consul_id = self.db.query(UsuarioModel).filter(UsuarioModel.id == id).first()
            return consul_id
    