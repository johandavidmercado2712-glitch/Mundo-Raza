"""
Punto de entrada principal de la aplicación Flask.
Configura y ejecuta el servidor.
"""
from flask import Flask, jsonify
from flask_cors import CORS
import config

# Crear aplicación Flask
app = Flask(__name__)

# Habilitar CORS para conectar con el frontend
CORS(app)

# Registrar blueprints (rutas)
from routes.dog import router as dog_router
app.register_blueprint(dog_router)


@app.route("/")
def root():
    """ endpoint raíz - verifica que la API está funcionando"""
    return jsonify({"message": "API POV funcionando"})


# Ejecutar servidor
if __name__ == "__main__":
    app.run(
        host=config.Config.HOST,
        port=config.Config.PORT,
        debug=config.Config.DEBUG
    )