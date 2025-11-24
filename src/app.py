import os
from flask import Flask, request, jsonify
from openai import OpenAI
from dotenv import load_dotenv

# 1. Cargar el archivo .env al inicio
load_dotenv() 

# 2. Inicializar Flask y el Cliente de OpenAI
app = Flask(__name__)
# El cliente de OpenAI automáticamente usa la clave de la variable de entorno
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY")) 

# 3. Definir el Endpoint (La ruta que recibirá peticiones)
@app.route('/generate', methods=['POST'])
def generate_content():
    # Asegurarse de que recibimos JSON
    data = request.get_json()
    
    # 4. Validar los datos de entrada
    if not data or 'topic' not in data:
        return jsonify({"error": "Falta el campo 'topic' en la solicitud JSON"}), 400

    topic = data['topic']
    
    # 5. Ingeniería del Prompt: Dar contexto y formato a la IA
    prompt = f"Eres un experto en marketing digital. Genera tres ideas cortas y creativas para un post de Instagram sobre el siguiente tema: '{topic}'. La respuesta debe estar en formato de lista."

    try:
        # 6. Llamada a la API de OpenAI (La Integración de la IA)
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo", # Modelo rápido y económico para esta prueba
            messages=[
                {"role": "system", "content": "Eres un experto en marketing digital, creativo y conciso."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=200
        )
        
        # 7. Procesar y devolver la respuesta
        ai_response = completion.choices[0].message.content
        return jsonify({"success": True, "generated_content": ai_response})

    except Exception as e:
        # Manejo de errores de la API (Crucial en producción)
        print(f"Error al llamar a OpenAI: {e}")
        return jsonify({"error": "Error interno del servidor o de la API de IA"}), 500

# 8. Código para iniciar el servidor
if __name__ == '__main__':
    # Usamos debug=True para que el servidor se reinicie automáticamente al guardar
    app.run(debug=True)