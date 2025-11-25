import os
from flask import Flask, request, jsonify
from openai import OpenAI
from dotenv import load_dotenv

# Importaciones CLAVE
from src.database import db, CacheEntry 
# FIN DE IMPORTACIONES CLAVE

# Cargar el archivo .env al inicio
load_dotenv() 

# Usamos la fábrica para crear la aplicación
def create_app(test_config=None):
    # 1. Inicializar Flask
    app = Flask(__name__)

    # 2. Configuración (se aplica tanto a app.run como a setup_db)
    # Importar path y os es necesario si no lo hiciste arriba, pero ya deberían estar
    # Importa os si no lo has hecho: import os 
    
    # Define la ruta absoluta al archivo de base de datos
    basedir = os.path.abspath(os.path.dirname(__file__))
    db_path = os.path.join(basedir, '..', 'cache.db') # Retrocede un nivel para guardarlo en la raíz

    app.config.from_mapping(
        SQLALCHEMY_DATABASE_URI=f'sqlite:///{db_path}', # <-- USAMOS LA RUTA SEGURA
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
    )
    
    # 3. Inicializar DB
    db.init_app(app)

    # 4. Inicializar OpenAI
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    # 5. Definir el Endpoint (Ruta)
    @app.route('/generate', methods=['POST'])
    def generate_content():
        # ... (Toda la lógica de Caching/OpenAI va aquí)
        data = request.get_json()
        if not data or 'topic' not in data:
            return jsonify({"error": "Falta el campo 'topic' en la solicitud JSON"}), 400
        
        topic = data['topic']

        # BÚSQUEDA EN CACHÉ
        cache_hit = CacheEntry.query.filter_by(request_key=topic).first()
        
        if cache_hit:
            print(f"CACHE HIT: Devolviendo respuesta en caché para '{topic}'")
            return jsonify({"success": True, "source": "cache", "generated_content": cache_hit.response_data})

        # CACHE MISS
        prompt = f"Eres un experto en marketing digital. Genera tres ideas cortas y creativas para un post de Instagram sobre el siguiente tema: '{topic}'. La respuesta debe estar en formato de lista."

        try:
            completion = client.chat.completions.create(
                model="gpt-3.5-turbo", 
                messages=[
                    {"role": "system", "content": "Eres un experto en marketing digital, creativo y conciso."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=200
            )
            
            ai_response = completion.choices[0].message.content
            
            # GUARDAR EN CACHÉ
            new_cache_entry = CacheEntry(request_key=topic, response_data=ai_response)
            db.session.add(new_cache_entry)
            db.session.commit()
            
            return jsonify({"success": True, "source": "openai", "generated_content": ai_response})

        except Exception as e:
            print(f"Error al llamar a OpenAI: {e}")
            return jsonify({"error": "Error interno del servidor o de la API de IA"}), 500
            
    return app

# Inicializa la app fuera de la función para el comando 'python src/app.py'
app = create_app()

# Código para iniciar el servidor
if __name__ == '__main__':
    app.run(debug=True, port=5001)