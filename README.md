# PsicoAgenda

**Sistema web de gestión de pacientes y citas para profesionales de psicología.**

PsicoAgenda es un proyecto de desarrollo Full Stack cuyo objetivo es facilitar la administración de pacientes, la organización de citas y la gestión de una consulta psicológica mediante una plataforma web.

El proyecto se desarrolla utilizando Python, Django y PostgreSQL para el backend, y React para el frontend.

> Estado del proyecto: En desarrollo.

## Objetivos

- Centralizar la información administrativa de los pacientes.
- Facilitar la programación y administración de citas.
- Organizar la disponibilidad horaria de la consulta.
- Gestionar usuarios y permisos de acceso.
- Proporcionar herramientas para consultar información y generar reportes.

## Tecnologías utilizadas

### Backend
- Python
- Django
- Django REST Framework
- PostgreSQL
- Psycopg

### Frontend
- React
- JavaScript
- CSS

### Herramientas
- Visual Studio Code
- Git
- GitHub
- pgAdmin 4

## Arquitectura del proyecto

```text
PsicoAgenda/
│
├── backend/
│   ├── config/
│   ├── patients/
│   ├── appointments/
│   ├── services/
│   ├── manage.py
│   └── requirements.txt
│
├── .gitignore
└── README.md
```

El backend está organizado mediante aplicaciones Django independientes para separar las responsabilidades del sistema.

## Funcionalidades

### Implementadas
- Configuración inicial de Django.
- Conexión con PostgreSQL.
- Creación de aplicaciones Django.
- Modelo inicial de pacientes.
- Validación del RUT chileno.
- Panel administrativo de Django.
- Configuración de Git y GitHub.

### En desarrollo
- API REST para pacientes.
- Registro, consulta, edición y desactivación de pacientes.
- Gestión de citas y disponibilidad horaria.
- Administración de servicios.
- Autenticación y permisos.
- Interfaz web con React.
- Dashboard y reportes.

## Instalación y ejecución

### Requisitos
- Python 3.13 o compatible.
- PostgreSQL.
- Git.
- Node.js y npm (para el futuro frontend).

### 1. Clonar el repositorio

```bash
git clone https://github.com/J9brou/PsicoAgenda.git
cd PsicoAgenda
```

### 2. Preparar el backend

```bash
cd backend
python -m venv venv
```

En Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Instalar dependencias

```bash
python -m pip install -r requirements.txt
```

### 4. Configurar variables de entorno

Crear un archivo `.env` dentro de `backend`:

```env
DB_NAME=psicoagenda_db
DB_USER=psicoagenda_user
DB_PASSWORD=TU_CONTRASEÑA
DB_HOST=localhost
DB_PORT=5432
```

Crear previamente la base de datos y el usuario correspondiente en PostgreSQL.

### 5. Ejecutar migraciones

```bash
python manage.py migrate
```

### 6. Crear usuario administrador

```bash
python manage.py createsuperuser
```

### 7. Iniciar el servidor

```bash
python manage.py runserver
```

Acceder al administrador:

http://127.0.0.1:8000/admin/

## Seguridad y privacidad

El proyecto contempla el manejo de información personal, por lo que se considera importante implementar controles de acceso, protección de credenciales y medidas de seguridad para los datos almacenados.

Durante el desarrollo se utilizarán datos ficticios. No se deben publicar datos reales de pacientes, contraseñas ni archivos de configuración privados.

## Autor

Proyecto personal desarrollado como parte del aprendizaje y aplicación de conocimientos de Ingeniería Informática y desarrollo Full Stack.

**Repositorio:** https://github.com/J9brou/PsicoAgenda
