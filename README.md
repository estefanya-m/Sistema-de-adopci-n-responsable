# Adopción Responsable — Flask + PostgreSQL

Sistema web para un refugio de perros y gatos. Patrón Application Factory, Blueprints,
Flask-SQLAlchemy, Flask-Migrate, Flask-Login, Flask-WTF (CSRF) y Bootstrap 5.

## Cómo ejecutarlo (Windows, VS Code)

1. Abre la carpeta del proyecto en VS Code y una terminal (Ctrl + `).
2. Crear y activar el entorno virtual:
       python -m venv .venv
       .venv\Scripts\activate
3. Instalar dependencias:
       pip install -r requirements.txt
4. Crear la base de datos en PostgreSQL (una sola vez), en pgAdmin o con psql:
       CREATE DATABASE adopcion_db;
5. Copiar `.env.example` como `.env` y poner tu contraseña de Postgres en DATABASE_URL.
6. Migraciones (igual que en clase):
       flask db init
       flask db migrate -m "crear tablas"
       flask db upgrade
7. Datos iniciales (roles, especies, vacunas y administrador):
       python seed.py
8. Iniciar:
       flask run
   Abrir http://127.0.0.1:5000

Administrador inicial: admin@adopcion.bo / Admin2026 (cámbiala después).

## Imágenes del carrusel
Guarda 4 fotos (perros y gatos) en `app/static/img/` con los nombres
`carrusel1.jpg`, `carrusel2.jpg`, `carrusel3.jpg`, `carrusel4.jpg`.
Si faltan, el carrusel igual se ve con el fondo azul.

## Backup
    python backup.py      (requiere pg_dump en el PATH; guarda en la carpeta backups/)

## Módulos
| Módulo | Archivo | Qué hace |
|---|---|---|
| auth | app/auth.py | Login, registro, cierre de sesión, cuenta bloqueada |
| main | app/main.py | Inicio con carrusel, quiénes somos y requisitos |
| mascotas | app/mascotas.py | Catálogo con filtro (adoptante) y CRUD completo (admin) |
| adopciones | app/adopciones.py | Formulario de compromiso imprimible, mis solicitudes, aprobar/rechazar, filtros por estado y fecha |
| seguimientos | app/seguimientos.py | 3 controles mensuales, finalizar adopción, API REST de búsqueda |
| admin | app/admin.py | Panel con estadísticas, usuarios (bloquear), vacunas (CRUD) |
