### MongoDB Client ###

import os
from pymongo import MongoClient
from pymongo.server_api import ServerApi
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

# Obtener la URI de MongoDB y el nombre de la base de datos desde las variables de entorno
MONGODB_URI = os.getenv("MONGODB_URI")
DB_NAME = os.getenv("DB_NAME", "mahoraga")  # Valor por defecto si no se especifica

# Validar que la URI de MongoDB esté configurada
if not MONGODB_URI:
    raise ValueError("MONGODB_URI no está configurada. Por favor, configura esta variable de entorno.")

# Crear cliente de MongoDB
client = MongoClient(MONGODB_URI, server_api=ServerApi('1'))[DB_NAME]

# Verificar conexión
try:
    client.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(f"Error al conectar a MongoDB: {e}")
    raise