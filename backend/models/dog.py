"""
Modelos de datos para la aplicación.
Define las estructuras de datos usadas en el API.
"""


class DogSearchModel:
    """Modelo para buscar razas de perros.Attributes: raza (str): Nombre de la raza a buscar"""
    
    def __init__(self, raza: str = None):
        self.raza = raza