"""
Configuración centralizada de la aplicación.
Carga variables de entorno y provee acceso a configuraciones.
"""
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Clase de configuraciónglobal"""

    # API de The Dog
    DOG_API_URL = "https://api.thedogapi.com/v1"
    DOG_API_KEY = os.environ.get("DOG_API_KEY", "")

    # Configuración del servidor
    HOST = os.environ.get("HOST", "0.0.0.0")
    PORT = int(os.environ.get("PORT", 5000))
    DEBUG = os.environ.get("DEBUG", "True").lower() == "true"