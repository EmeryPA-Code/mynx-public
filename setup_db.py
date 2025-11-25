from src.app import create_app
from src.database import db

# Crea la aplicación para cargar la configuración de la DB
app = create_app()

# Ahora la DB está registrada y podemos crear las tablas
with app.app_context():
    db.create_all()
    print("Base de datos de caché inicializada exitosamente.")