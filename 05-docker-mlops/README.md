# 05 · Docker MLOps

**PDF:** `Unit 4 - Práctica Docker MLOps.pdf`
**Qué hace:** el modelo (`model.pkl`) se sirve con una API Flask (`/predict`), una web Streamlit la consulta, y las dos van en contenedores separados (microservicios) levantados con Docker Compose.

## Archivos (en la raíz del repo)
- `app.py`: API Flask. `POST /predict` con `{"features": [4 números]}` → `{"prediction": 0|1|2}`. Escucha en `0.0.0.0:5000`.
- `app_web.py`: web Streamlit (puerto 8501). Lee la URL de la API de `API_URL`.
- `Dockerfile`: imagen de la API (copia `requirements.txt`, `pip install`, `app.py`, `model.pkl`).
- `Dockerfile.web`: imagen de la web.
- `docker-compose.yml`: los dos servicios; la web usa `API_URL=http://mlops-api:5000/predict`.

## Comandos en orden (capturas del examen)
```bash
python train.py                                        # genera model.pkl (el Dockerfile lo copia)
docker build -t almudena789/mlops-api .
docker build -t almudena789/mlops-web -f Dockerfile.web .
docker images
docker compose up -d
docker ps
docker logs mlops-api
docker logs mlops-web
# Navegador: http://localhost:8501 → Obtener Predicción
curl -X POST -H "Content-Type: application/json" -d '{"features": [5.1, 3.5, 1.4, 0.2]}' http://localhost:5000/predict
docker compose down
```
Subir a Docker Hub: `docker login` + `docker push almudena789/mlops-api` (y `mlops-web`).

## Qué cambiar si me piden…
- **Otro puerto de la API** (p. ej. 5500): `app.py` (`port=`), `Dockerfile` (`EXPOSE`), `docker-compose.yml` (`ports` y `API_URL`).
- **Otros nombres de imagen** (p. ej. `mlops-exam-api`): `-t` del `docker build` e `image:` del compose.
- **Otros nombres de contenedor**: `container_name:` del compose (y el host de `API_URL` = nombre del **servicio**).

## Errores típicos
- `404` en `/predict` en local → otro programa en el 5000 (`netstat -ano | grep :5000`, `taskkill //PID X //F`).
- `Empty reply from server` → la API aún arrancaba: espera y mira `docker logs`.
- `container name "/X" is already in use` → `docker rm -f X`.
- La web no conecta en Compose → `API_URL` con `localhost` en vez del nombre del servicio.
- `COPY model.pkl` falla en el build → falta entrenar (`python train.py`).