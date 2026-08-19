
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker 

conexion_url = "mysql+pymysql://canela:1313@db:3306/cat_pro" 

engine = create_engine(url=conexion_url)

session_local = sessionmaker(autoflush=False, autocommit=False, bind=engine)

Base = declarative_base() 

def get_db(): 
    db = session_local()
    try: 
        yield db 
    finally:
        db.close()
    