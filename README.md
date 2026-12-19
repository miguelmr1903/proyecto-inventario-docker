# Sistema de Inventarios con Docker y Docker Compose

Aplicación web en **Python (Flask)** conectada a **MySQL 8.0** en contenedores independientes mediante una red interna de Docker y un volumen persistente.

## Estructura del proyecto
- `app/`: Código fuente de la aplicación Flask (`app.py`, `requirements.txt`, `templates/index.html`).
- `db/`: Script SQL inicial (`init.sql`) que crea la tabla `productos` e inserta datos de prueba.
- `Dockerfile`: Define la imagen reproducible de la aplicación.
- `compose.yaml`: Orquesta los servicios `app` y `mysql`, la red `red-inventario` y el volumen `mysqldata`.
- `.env.example`: Variables de entorno requeridas (sin credenciales reales).
- `.dockerignore`: Excluye archivos innecesarios y secretos del contexto de construcción.
- `evidencias/`: Capturas de las pruebas de despliegue y persistencia.

## Requisitos
- Docker y Docker Compose instalados.

## Despliegue y uso
1. Crear el archivo de variables de entorno local:
   ```powershell
   Copy-Item .env.example .env