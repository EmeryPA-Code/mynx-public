from flask_sqlalchemy import SQLAlchemy

# Inicializamos la variable DB sin la aplicación
db = SQLAlchemy()

# Modelo de base de datos para almacenar la caché
class CacheEntry(db.Model):
    __tablename__ = 'cache_entry' # Para asegurar el nombre de la tabla
    id = db.Column(db.Integer, primary_key=True)
    request_key = db.Column(db.String(500), unique=True, nullable=False)
    response_data = db.Column(db.Text, nullable=False)