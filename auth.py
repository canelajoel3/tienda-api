from passlib.context import CryptContext 
from jwt.exceptions import ExpiredSignatureError, InvalidTokenError
from fastapi import HTTPException
import jwt
from datetime import datetime ,timezone, timedelta

SECRET_KEY = "tu_clave_secreta"
ALGORITHM = "HS256"
EXPIRE_MINUTES = 30 

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hashear_password(password: str) -> str: 

    passw_cifrada = pwd_context.hash(password) 
    return passw_cifrada

def verificar_password(password: str, hash: str) -> bool: 

    passw_verificada = pwd_context.verify(password, hash)
    return passw_verificada

def crear_token(data: dict) -> str: 

    payload = data.copy()
    tiempo_expiracion = datetime.now(timezone.utc) + timedelta(minutes=EXPIRE_MINUTES)
    payload["exp"] = tiempo_expiracion
    token = jwt.encode(payload, SECRET_KEY, algorithm= ALGORITHM)

    return token 

def verificar_token(token: str) -> dict: 

    try: 
        payload = jwt.decode(token, SECRET_KEY, algorithms=ALGORITHM)
        return payload 
    except ExpiredSignatureError: 
        raise HTTPException(status_code=401, detail="El token ha caducado")
    except InvalidTokenError:
        raise HTTPException(status_code=401, detail="Token inválido o firma incorrecta")