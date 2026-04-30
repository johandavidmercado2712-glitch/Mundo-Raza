# Estructura MVC en Python

backend/
├── models/      # Definición de datos (esquemas DB)
├── views/      # Serialización (respuestas JSON)
├── controllers/# Lógica de negocio
├── routes/     # Endpoints URLs
└── utils/      # Funciones auxiliares

## Flujo típico:
Routes → Controllers → Models → Views → Response