# 🎓 Sistema de Gestión Escolar con MongoDB y Python

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![MongoDB](https://img.shields.io/badge/MongoDB-Atlas-green)
![Status](https://img.shields.io/badge/Status-Terminado-success)

Este proyecto es una implementación práctica de una base de datos NoSQL (**MongoDB Atlas**) conectada a una aplicación de consola en **Python**. Permite realizar operaciones CRUD (Crear, Leer, Buscar) sobre una colección de estudiantes universitarios en la nube.

Proyecto realizado como parte de la materia **Base de Datos**.

---

## 🚀 Características

* **Conexión a la Nube:** Persistencia de datos utilizando un clúster gratuito en MongoDB Atlas.
* **Seguridad:** Manejo de credenciales mediante variables de entorno (`.env`), evitando exponer contraseñas en el código fuente.
* **Gestión de Estudiantes:**
    * ✅ Insertar nuevos registros (Documentos JSON).
    * ✅ Listar todos los estudiantes registrados.
    * ✅ Búsqueda inteligente por carrera (Case-insensitive).
* **Entorno Profesional:** Estructura modular con entorno virtual (`venv`) y gestión de dependencias.

---

## 🛠️ Tecnologías Utilizadas

* **Lenguaje:** Python 3.x
* **Base de Datos:** MongoDB Atlas (Cloud)
* **Librerías:**
    * `pymongo`: Driver oficial de MongoDB para Python.
    * `python-dotenv`: Para carga de variables de seguridad.
    * `dnspython`: Soporte para conexión `mongodb+srv`.

---

## ⚙️ Instalación y Configuración

Sigue estos pasos para ejecutar el proyecto en tu máquina local:

### 1. Clonar el repositorio
```bash
git clone <URL_DE_TU_REPOSITORIO>
cd Practica2_Mongo

python -m venv venv
.\venv\Scripts\activate

pip install -r requirements.txt

MONGO_URI=mongodb+srv://<usuario>:<password>@<cluster>.mongodb.net/bduniversidad?retryWrites=true&w=majority


python mongodb_conexion.py

==============================
   SISTEMA DE GESTIÓN ESCOLAR
==============================
1. ➕ Insertar estudiante
2. 📋 Listar todos los estudiantes
3. 🔍 Buscar por carrera
4. 🚪 Salir

