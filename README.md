# Reto Técnico – Analista e-Commerce 🚀

Este proyecto es una API RESTful desarrollada con **FastAPI** y **SQLite** como base de datos, que permite la gestión de productos protegida con autenticación JWT.

---

## 📌 Requisitos

-   Python 3.10+
-   pip

---

## ⚙️ Instalación

1. Clona el repositorio:

```bash
git clone https://github.com/brayan-netizen/prueba-back-py.git
cd prueba-back-py
```

2. Crea y activa un entorno virtual (opcional pero recomendado):

```bash
python -m venv venv
source venv/bin/activate  # en Windows: venv\Scripts\activate
```

3. Instala las dependencias:

```bash
pip install -r requirements.txt
```

---

## 🚀 Ejecutar el servidor

```bash
uvicorn app.main:app --reload
```

La API estará disponible en:  
📍 http://127.0.0.1:8000 o en api publica https://prueba-back-py.onrender.com/ cámbiala según su uso

Documentación interactiva:  
📘 Swagger UI → http://127.0.0.1:8000/docs  
📘 Redoc → http://127.0.0.1:8000/redoc

---

## 🔐 Usuario por defecto

| Usuario | Contraseña |
| ------- | ---------- |
| admin   | admin123   |

Este usuario se crea automáticamente al iniciar la app si no existe.

---

## 📫 Cómo probar la API

### 1. Obtener token JWT

```bash
curl -X POST http://127.0.0.1:8000/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123"
```

### 2. Usar el token en el header

```http
Authorization: Bearer TU_TOKEN_JWT
```

---

## 🧪 Endpoints protegidos

### 🔹 Crear producto

```bash
curl -X POST http://127.0.0.1:8000/products \
  -H "Authorization: Bearer TU_TOKEN_JWT" \
  -H "Content-Type: application/json" \
  -d '{"name":"Zapatos","description":"Talla 42","price":120.00,"stock":10}'
```

### 🔹 Listar productos

```bash
curl -X GET http://127.0.0.1:8000/products \
  -H "Authorization: Bearer TU_TOKEN_JWT"
```

### 🔹 Obtener producto por ID

```bash
curl -X GET http://127.0.0.1:8000/products/1 \
  -H "Authorization: Bearer TU_TOKEN_JWT"
```

### 🔹 Actualizar producto

```bash
curl -X PUT http://127.0.0.1:8000/products/1 \
  -H "Authorization: Bearer TU_TOKEN_JWT" \
  -H "Content-Type: application/json" \
  -d '{"name":"Zapatos nuevos","description":"Negros","price":130.00,"stock":15}'
```

### 🔹 Eliminar producto

```bash
curl -X DELETE http://127.0.0.1:8000/products/1 \
  -H "Authorization: Bearer TU_TOKEN_JWT"
```

---

## 🧱 Estructura del proyecto

```
ecommerce-challenge/
├── app/
│   ├── __init__.py
│   ├── main.py              # Punto de entrada principal
│   ├── models.py            # Modelos SQLAlchemy
│   ├── schemas.py           # Esquemas Pydantic
│   ├── auth.py              # Lógica JWT
│   ├── crud.py              # Operaciones con la base de datos
│   ├── database.py          # Conexión y sesión DB
│   └── deps.py              # Dependencias de seguridad
├── requirements.txt
└── README.md
```

---

## 📋 Validaciones implementadas

-   🔒 Autenticación JWT obligatoria en todos los endpoints
-   📌 Nombre del producto no puede ser vacío
-   📌 Precio y stock no pueden ser negativos
-   🧩 Validación automática con Pydantic v2

---

## 🛠️ Crear la base de datos manualmente (opcional)

La DB se genera automáticamente en `sqlite:///./products.db`, pero puedes iniciar manualmente con:

```python
from app.database import Base, engine
from app import models

Base.metadata.create_all(bind=engine)
```

---

## 🧪 Ejecutar pruebas

### En Windows CMD:

```cmd
set PYTHONPATH=.
pytest tests/
```

### En Windows BASH:

```bash
export PYTHONPATH=.
pytest tests/
```

---
