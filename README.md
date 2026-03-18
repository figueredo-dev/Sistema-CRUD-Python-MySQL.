# Sistema de Gestión de Usuarios (Python & MySQL)

Este es un proyecto práctico que desarrolla un sistema CRUD completo para la gestión de usuarios, integrando una base de datos relacional con una interfaz de consola funcional.

## ¿Qué hace este script?

* **Gestión Completa (CRUD):** Permite Crear, Leer, Actualizar y Eliminar registros de usuarios.
* **Arquitectura DAO:** Implementa un patrón de diseño para separar la lógica de negocio de la base de datos.
* **Validación de Datos:** Asegura que la información se guarde correctamente en el servidor local.
* **Conexión Persistente:** Utiliza controladores eficientes para mantener la integridad de la base de datos.

## Tecnologías utilizadas

* **Python 3.12**
* **MySQL Connector** (Librería nativa para comunicación con SQL)
* **MySQL Workbench** (Almacenamiento y gestión de tablas)
* **Entornos Virtuales (.venv)** (Aislamiento de dependencias)

---

## Guía de Configuración

Para poner en marcha el sistema, sigue estos pasos:

### 1. Preparar la Base de Datos
Ejecuta el siguiente script en tu servidor de MySQL:

```sql
CREATE DATABASE sistema_usuarios;
USE sistema_usuarios;

CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100),
    email VARCHAR(100)
);
```
### 2. Configuración de Python
Copia y pega estos comandos uno por uno en la terminal:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python main.py
