# 04 · Docker

**PDF:** `Unit 4 - Práctica Docker.pdf`
**Qué hace:** imagen = plantilla (foto de los archivos en el `build`); contenedor = imagen en ejecución. Compose levanta varios contenedores juntos.

## 1. Comandos básicos (pág. 2-3)
```bash
docker run -d -p 8080:80 nginx:alpine   # -d segundo plano, -p HOST:CONTENEDOR
docker ps                               # contenedores corriendo
docker ps -a                            # también los parados (Exited (0) = bien)
docker logs <nombre|id>                 # lo que escribe el contenedor
docker run nginx:alpine echo "Hola"     # sustituye el comando por defecto
docker run -it nginx:alpine /bin/sh     # shell interactiva dentro
docker stop <nombre> && docker rm <nombre>
```

## 2. Imagen propia + Docker Hub (pág. 3-5) → `mi_contenedor/`
`Dockerfile`:
```dockerfile
FROM nginx:alpine                       # imagen base
ADD index.html /usr/share/nginx/html    # copia el archivo dentro
```
```bash
docker image build -t almudena-icai-html:latest .   # . = contexto (carpeta)
docker run -d -p 8081:80 almudena-icai-html:latest
docker login
docker tag almudena-icai-html:latest almudena789/almudena-icai-html:latest
docker push almudena789/almudena-icai-html:latest
```
Si cambio un archivo → volver a hacer `build` + contenedor nuevo (la imagen es una foto).

## 3. Docker Compose (pág. 6-13) → `wordpress-compose/`
```bash
docker compose up -d        # crea red + volumen + contenedores
docker compose ps
docker compose logs web     # logs de un servicio
docker compose images
docker compose down         # borra contenedores y red; el volumen SE QUEDA
docker compose down -v      # borra también los volúmenes (se pierden los datos)
docker volume ls
```
- Los servicios se encuentran **por su nombre** (`WORDPRESS_DB_HOST=db`), gracias al DNS interno de Compose.
- `ports` solo hace falta para entrar desde tu ordenador; entre contenedores no.
- Compose pone como prefijo el nombre de la carpeta: `wordpress-compose_data`.

## Errores típicos
- `port is already allocated` → ese puerto del host ya lo usa otro contenedor: otro `-p` o `docker stop`.
- El navegador enseña la web vieja → caché: `Ctrl+F5`.
- Cambié el código y no se ve → falta volver a hacer `build`.
- `Exited (137)` → el contenedor fue matado (en Kubernetes: OOMKilled).