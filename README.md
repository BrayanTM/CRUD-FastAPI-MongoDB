# 🚀 CRUD FastAPI + MongoDB

API RESTful construida con **FastAPI** y **MongoDB** que implementa operaciones CRUD completas para gestión de usuarios.

[![FastAPI](https://img.shields.io/badge/FastAPI-0.118.0-009688?style=flat&logo=fastapi)](https://fastapi.tiangolo.com/)
[![MongoDB](https://img.shields.io/badge/MongoDB-8.0-47A248?style=flat&logo=mongodb&logoColor=white)](https://www.mongodb.com/)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)

## 📋 Tabla de Contenidos

- [Características](#-características)
- [Tecnologías](#-tecnologías)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [Requisitos Previos](#-requisitos-previos)
- [Instalación](#-instalación)
- [Configuración](#-configuración)
- [Uso](#-uso)
- [Endpoints de la API](#-endpoints-de-la-api)
- [Despliegue en Vercel](#-despliegue-en-vercel)
- [Licencia](#-licencia)

## ✨ Características

- ✅ **CRUD Completo**: Crear, leer, actualizar y eliminar usuarios
- 🔐 **Variables de Entorno**: Configuración segura de credenciales
- 📝 **Validación de Datos**: Usando Pydantic para modelos robustos
- 🗄️ **MongoDB Atlas**: Conexión a base de datos en la nube
- 🐳 **Docker Support**: Desarrollo local con Docker Compose
- 📚 **Documentación Automática**: Swagger UI y ReDoc
- 🚀 **Listo para Producción**: Configurado para despliegue en Vercel

## 🛠️ Tecnologías

### Backend
- **FastAPI** - Framework web moderno y rápido
- **Pydantic** - Validación de datos y configuración
- **PyMongo** - Driver oficial de MongoDB para Python
- **Python-dotenv** - Gestión de variables de entorno

### Base de Datos
- **MongoDB Atlas** - Base de datos NoSQL en la nube
- **MongoDB Local** - Desarrollo local con Docker

### DevOps
- **Docker & Docker Compose** - Contenedorización
- **Vercel** - Plataforma de despliegue

## 📁 Estructura del Proyecto

```
CRUD-FastAPI-MongoDB/
├── db/
│   ├── client.py              # Cliente de conexión a MongoDB
│   ├── models/
│   │   └── user.py            # Modelo de datos de Usuario (Pydantic)
│   └── schemas/
│       └── user.py            # Esquemas de serialización
├── routers/
│   └── users_db.py            # Endpoints de la API de usuarios
├── .env                       # Variables de entorno (NO subir a Git)
├── .env.example               # Plantilla de variables de entorno
├── .gitignore                 # Archivos ignorados por Git
├── docker-compose.yml         # Configuración de contenedores
├── main.py                    # Punto de entrada de la aplicación
├── requirements.txt           # Dependencias de Python
├── vercel.json                # Configuración de Vercel
├── ENV_SETUP.md               # Guía de configuración de variables
└── README.md                  # Este archivo
```

## 📦 Requisitos Previos

- **Python 3.12+**
- **MongoDB Atlas** (cuenta gratuita) o **Docker** para desarrollo local
- **Git**
- **(Opcional) Docker y Docker Compose** para desarrollo local

## 🔧 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/BrayanTM/CRUD-FastAPI-MongoDB.git
cd CRUD-FastAPI-MongoDB
```

### 2. Crear entorno virtual

```bash
python -m venv .venv

# En Linux/Mac
source .venv/bin/activate

# En Windows
.venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

## ⚙️ Configuración

### Variables de Entorno

1. **Copia el archivo de ejemplo:**

```bash
cp .env.example .env
```

2. **Edita el archivo `.env` con tus credenciales:**

```env
MONGODB_URI=mongodb+srv://usuario:contraseña@cluster.mongodb.net/?retryWrites=true&w=majority
DB_NAME=db_name
```

### Opciones de Base de Datos

#### Opción 1: MongoDB Atlas (Recomendado para Producción)

1. Crea una cuenta en [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Crea un cluster gratuito
3. Configura un usuario de base de datos
4. Obtén la URI de conexión
5. Agrégala a tu archivo `.env`

#### Opción 2: MongoDB Local con Docker

```bash
# Iniciar MongoDB y Mongo Express
docker-compose up -d

# Mongo Express estará disponible en: http://localhost:8081
# Usuario: admin
# Contraseña: admin123

# Actualiza tu .env con la URI local:
# MONGODB_URI=mongodb://root:superseguro@localhost:27017/?authSource=admin
# DB_NAME=local
```

## 🚀 Uso

### Iniciar el servidor de desarrollo

```bash
uvicorn main:app --reload
```

La API estará disponible en: **http://localhost:8000**

### Documentación Interactiva

- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

## 📡 Endpoints de la API

### Base URL: `/usersdb`

| Método | Endpoint | Descripción | Body |
|--------|----------|-------------|------|
| `GET` | `/usersdb/` | Obtener todos los usuarios | - |
| `GET` | `/usersdb/{id}` | Obtener usuario por ID | - |
| `POST` | `/usersdb/` | Crear nuevo usuario | `{"username": "string", "email": "string"}` |
| `PUT` | `/usersdb/{id}` | Actualizar usuario | `{"id": "string", "username": "string", "email": "string"}` |
| `DELETE` | `/usersdb/{id}` | Eliminar usuario | - |

### Ejemplos de Uso

#### Crear un usuario

```bash
curl -X POST "http://localhost:8000/usersdb/" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com"
  }'
```

#### Obtener todos los usuarios

```bash
curl -X GET "http://localhost:8000/usersdb/"
```

#### Obtener usuario por ID

```bash
curl -X GET "http://localhost:8000/usersdb/68e1a7fed9186aaf8aa7bff5"
```

#### Actualizar usuario

```bash
curl -X PUT "http://localhost:8000/usersdb/68e1a7fed9186aaf8aa7bff5" \
  -H "Content-Type: application/json" \
  -d '{
    "id": "68e1a7fed9186aaf8aa7bff5",
    "username": "john_updated",
    "email": "john.updated@example.com"
  }'
```

#### Eliminar usuario

```bash
curl -X DELETE "http://localhost:8000/usersdb/68e1a7fed9186aaf8aa7bff5"
```

### Modelo de Usuario

```json
{
  "id": "string (opcional para creación)",
  "username": "string (requerido)",
  "email": "string (requerido, único)"
}
```

## 🌐 Despliegue en Vercel

### Preparación

1. **Asegúrate de tener las variables de entorno configuradas localmente**

2. **Verifica que tu `.gitignore` incluya `.env`** (para no subir credenciales)

### Despliegue

#### Opción 1: Desde la interfaz de Vercel

1. Ve a [Vercel](https://vercel.com) e importa tu repositorio
2. Configura las variables de entorno en **Settings** → **Environment Variables**:
   - `MONGODB_URI`: Tu URI de MongoDB Atlas
   - `DB_NAME`: Nombre de tu base de datos
3. Despliega el proyecto

#### Opción 2: Con Vercel CLI

```bash
# Instalar Vercel CLI
npm i -g vercel

# Login
vercel login

# Configurar variables de entorno
vercel env add MONGODB_URI
vercel env add DB_NAME

# Desplegar
vercel --prod
```

### Verificar el Despliegue

Una vez desplegado, tu API estará disponible en:
- **Producción**: `https://tu-proyecto.vercel.app`
- **Documentación**: `https://tu-proyecto.vercel.app/docs`

## 🧪 Testing

```bash
# Verificar la conexión a la base de datos
python db/client.py

# Probar endpoints con la documentación interactiva
# http://localhost:8000/docs
```

## 🐛 Solución de Problemas

### Error: "MONGODB_URI no está configurada"

**Solución**: Asegúrate de tener el archivo `.env` con la variable `MONGODB_URI` configurada.

### Error de conexión a MongoDB

**Solución**: 
- Verifica que tu IP esté en la whitelist de MongoDB Atlas
- Comprueba que las credenciales sean correctas
- Asegúrate de que el cluster de MongoDB esté activo

### Error al importar módulos

**Solución**: Asegúrate de tener todas las dependencias instaladas:
```bash
pip install -r requirements.txt
```

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Haz fork del proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add: AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo [LICENSE](LICENSE) para más detalles.

## 👤 Autor

**BrayanTM**

- GitHub: [@BrayanTM](https://github.com/BrayanTM)

## 📚 Recursos Adicionales

- [Documentación de FastAPI](https://fastapi.tiangolo.com/)
- [Documentación de MongoDB](https://www.mongodb.com/docs/)
- [Documentación de PyMongo](https://pymongo.readthedocs.io/)
- [Guía de Vercel](https://vercel.com/docs)

---

⭐ **Si este proyecto te fue útil, considera darle una estrella en GitHub!**
