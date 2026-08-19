
from pydantic import BaseModel

class CategoriaCreate(BaseModel): 
    nombre: str
    descripcion: str 

class ProductoCreate(BaseModel):
    nombre: str
    precio: float
    stock: int
    categoria_id: int 

class CategoriaResponse(BaseModel):
    id: int 
    nombre: str
    descripcion: str 
    class Config:
        from_attributes = True 

class ProductoResponse(BaseModel): 
    id: int
    nombre: str 
    precio: float
    stock: int 
    categoria_id: int 
    class Config:
        from_attributes = True 

class ProductoStock(BaseModel):
    stock: int

class UsuarioCreate(BaseModel): 
    email: str
    password: str

class UsuarioResponse(BaseModel): 
    id: int
    email: str
    is_active: bool    
    class Config:
        from_attributes = True


class TokenResponse(BaseModel): 
    access_token: str
    token_type: str 

