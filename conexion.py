# conexion.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, User
from werkzeug.security import generate_password_hash

DB_URL = "sqlite:///usuarios.db"

def crear_db_y_usuarios():
    engine = create_engine(DB_URL, echo=False)
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()

    # Usuarios predeterminados (username, password en texto plano)
    usuarios = [
        ("Ara", "a123"),
        ("Yessi", "y123"),
        ("Mathi", "m123"),
        ("Esteban", "e123"),
        ("Nelson", "n123")
    ]

    # Solo agregar si no existen
    for username, pwd in usuarios:
        existente = session.query(User).filter_by(username=username).first()
        if not existente:
            hashed = generate_password_hash(pwd)
            user = User(username=username, password_hash=hashed)
            session.add(user)

    session.commit()
    session.close()
    print("Base de datos creada y usuarios predeterminados añadidos.")

if __name__ == "__main__":
    crear_db_y_usuarios()
