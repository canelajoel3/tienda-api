from repository import CategoriaRepository, ProductoRepository, UsuarioRepository
from models import CategoriaModel, ProductoModel, UsuarioModel
from fastapi import HTTPException, status
import auth

class CategoriaService:
    def __init__(self, repo: CategoriaRepository): 
        self.repo = repo


    def crear_categoria(self, nombre: str, descripcion: str) -> CategoriaModel: 
        return self.repo.crear(nombre, descripcion)


    def listar_categorias(self) -> list[CategoriaModel]:
        return self.repo.obtener_todos()
    

class ProductoService:
    def __init__(self, repo: ProductoRepository): 
        self.repo = repo


    def crear_producto(self, nombre: str, precio: float, stock: int, categoria_id: int) -> ProductoModel: 
        return self.repo.crear(nombre, precio, stock, categoria_id)


    def listar_productos(self) -> list[ProductoModel]: 
        return self.repo.obtener_todos()
    

    def obtener_producto(self, id: int) -> list[ProductoModel]: 
        product = self.repo.obtener_por_id(id)
        if not product: 
            raise HTTPException(status_code=404, detail="No existe este producto")

        return product

    def actualizar_stock(self, id: int, nuevo_stock) -> ProductoModel:
        return self.repo.actualizar_stock(id, nuevo_stock)


    def eliminar_producto(self, id: int) -> None: 
        return self.repo.eliminar(id)


    def productos_stock_bajo(self, minimo: int) -> list[ProductoModel]:
        return self.repo.stock_bajo(minimo)


class AuthService:
    def __init__(self, repo: UsuarioRepository):
        self.repo = repo 

    def registrar(self, email: str, password: str) -> UsuarioModel:
        consul_email = self.repo.obtener_por_email(email=email)
        if consul_email: 
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)

        password_hash = auth.hashear_password(password)
        return self.repo.crear(email, password_hash) 

    def login(self, email: str, password: str) -> dict: 
        consul_email = self.repo.obtener_por_email(email=email)
        if not consul_email:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

        password_verificada = auth.verificar_password(password, consul_email.password_hash)
        if not password_verificada:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciales incorrectas")


        token = auth.crear_token({"sub": email}) 
        return {"access_token": token, "token_type": "bearer"}

    def obtener_usuario_actual(self, token: str) -> UsuarioModel: 
        token_verificado = auth.verificar_token(token) 
        email = token_verificado["sub"]
        return self.repo.obtener_por_email(email)

        

    

