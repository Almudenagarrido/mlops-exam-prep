# Exam playbook (22/12)

Orden del examen y comandos exactos. Detalle de cada práctica en su carpeta (05, 06, 07).

## Dónde se ejecuta cada cosa
| Icono | Dónde | Cómo abrirlo |
|---|---|---|
| 💻 | **Git Bash en VS Code**, dentro de la carpeta del repo del examen | VS Code → Terminal → `+` → Git Bash. Comprueba con `pwd` que estás en la carpeta del repo |
| 🌐 | **Navegador** en tu ordenador | `localhost:...` |
| 🐙 | **GitHub (web)** | github.com → tu repo → Settings / Actions |
| ☁️ | **Cloud Shell** (Google Cloud) | console.cloud.google.com → icono `>_` arriba a la derecha |

## 0. Antes de empezar (5 min)
- Docker Desktop abierto (app de Windows) → "Engine running".
- 💻 Puertos libres: `docker ps` → si hay contenedores viejos en 5000/5500/8501/9090/3000: `docker rm -f <nombre>`.
- ☁️ GKE con nodos: `kubectl get nodes` → si sale `No resources found`:
  `gcloud container clusters resize mlops-gke-cluster --node-pool default-pool --num-nodes 2 --zone us-central1-a`

## 1. Leer el repo que te den (5 min): que todo cuadre
📝 En el editor de VS Code (abrir los archivos).
Apunta **puerto de la API** y **nombres** y comprueba que coinciden en:
| Dónde | Qué mirar |
|---|---|
| `app.py` | `app.run(port=...)` |
| `Dockerfile` | `EXPOSE ...` |
| `docker-compose.yml` | `image:`, `container_name:`, `ports:`, `API_URL=http://<servicio>:<puerto>/predict` |
| `prometheus.yaml` | target `<servicio>:<puerto>` |
| `api-deployment.yaml` / `api-service.yaml` | `image: gcr.io/<PROJECT_ID>/...`, `containerPort`, `port` |
| `web-deployment.yaml` | `API_URL=http://mlops-api-service:<puerto>/predict` |
| `.github/workflows/*.yaml` | nombres de imagen = los de los manifiestos |

Ejemplo del examen pasado (Alex): puerto **5500**, imágenes `mlops-exam-api` / `mlops-exam-web`, contenedores `mlops-exam-api` / `mlops-exam-web`.

## 2. Captura Docker: build, images, compose, ps
💻 Git Bash, en la carpeta del repo:
```bash
docker build -t mlops-exam-api .
docker build -t mlops-exam-web -f Dockerfile.web .
docker images
docker compose up -d
docker ps
```
(Usa los nombres que pida el `image:` del compose.)

## 3. Captura logs + web prediciendo
💻 Git Bash:
```bash
docker logs mlops-exam-api        # nombre = container_name del compose
docker logs mlops-exam-web
```
🌐 Navegador: `http://localhost:8501` → Obtener Predicción → captura.

## 4. Captura Grafana: 2 dashboards + PromQL
💻 Git Bash: generar predicciones (cambia el puerto si no es 5500):
```bash
for i in $(seq 1 10); do
  curl -s -X POST -H "Content-Type: application/json" -d '{"features": [5.1, 3.5, 1.4, 0.2]}' http://localhost:5500/predict
  curl -s -X POST -H "Content-Type: application/json" -d '{"features": [6.0, 2.9, 4.5, 1.5]}' http://localhost:5500/predict
  curl -s -X POST -H "Content-Type: application/json" -d '{"features": [6.9, 3.1, 5.8, 2.2]}' http://localhost:5500/predict
done
curl -s http://localhost:5500/metrics | grep iris
```
- 🌐 Prometheus `http://localhost:9090` → Status → Targets: todo **UP**.
- 🌐 Grafana `http://localhost:3000` (admin / admin) → Dashboards → New → Add visualization → Prometheus → **Code** → Run queries → Time series → Save.

| Dashboard | PromQL |
|---|---|
| Prometheus server uptime | `up{instance="prometheus:9090"}` |
| Predicciones IRIS | `iris_prediction_count_total{instance="mlops-api:5500"}` (target de `prometheus.yaml`) |

Pon rango **Last 5 minutes**. Captura con la consulta visible.

## 5. Captura GKE: pods funcionando
1. 🐙 Repo en GitHub (fork, o repo nuevo + 💻 `git remote add origin ...` y `git push`).
2. 🐙 GitHub → Settings → Secrets and variables → Actions:
   - Secret `GCP_SA_KEY` = contenido entero del `.json` de la service account
   - Variables `GCP_PROJECT_ID` = `project-c6924275-1d5c-49cb-b1b`, `GKE_CLUSTER` = `mlops-gke-cluster`, `GKE_ZONE` = `us-central1-a`
3. 📝 En los manifiestos (VS Code): `image: gcr.io/project-c6924275-1d5c-49cb-b1b/<imagen>:latest`.
4. 💻 Si falta `model.pkl` en el repo: `python train.py` y `git add -f model.pkl`.
5. 📝 Si el workflow no tiene `CLOUDSDK_CONTAINER_USE_APPLICATION_DEFAULT_CREDENTIALS: true` ni `kubectl rollout restart`, cópialos de mi `.github/workflows/gke.yaml`.
6. 💻 `git add . && git commit -m "..." && git push` → 🐙 pestaña **Actions** → esperar verde (si falla: abrir el run → `deploy-to-gke` → paso en rojo).
7. ☁️ Cloud Shell:
   ```bash
   gcloud container clusters get-credentials mlops-gke-cluster --zone us-central1-a
   kubectl get pods
   kubectl get svc        # EXTERNAL-IP del mlops-web-service
   ```
   Captura de `kubectl get pods` (Running 1/1) y de la web en 🌐 `http://<EXTERNAL-IP>`.

## 6. Errores típicos → solución
| Síntoma | Causa → arreglo |
|---|---|
| Pipeline falla en segundos | Falta o está mal el secret/variables → revisar nombres exactos |
| Falla en "Trivy Scan" | Librería con CVE CRITICAL → quitar de las imágenes lo que la API no usa (mlflow, dvc: usar `requirements-app.txt` mínimo) o fijar versión corregida (PDF Security pág. 4: `pyarrow==14.0.1`, `gunicorn==22.0.0`, `setuptools==70.0.0`) |
| Falla `docker push` | Falta rol **Editor** en la service account |
| Pod `Pending` | `kubectl describe pod <pod>` → Events. `no nodes available` → resize a 2 nodos |
| Pod `ErrImagePull` / `ImagePullBackOff` | Ruta de imagen o PROJECT_ID mal en el manifiesto |
| Pod `CrashLoopBackOff` | `kubectl logs <pod>` → error en el código o falta `model.pkl` |
| `Exited (137)` / OOMKilled | Se quedó sin memoria → subir `limits.memory` |
| Web no conecta con API | `API_URL` con `localhost` en vez del nombre del servicio, o puerto distinto |
| `port is already allocated` | `docker rm -f <contenedor>` o cambiar el puerto del host |
| `container name ... already in use` | `docker rm -f <nombre>` |
| Grafana sin datos | Target DOWN en Prometheus (puerto/nombre mal en `prometheus.yaml`) o rango de tiempo |
| Pods no cogen la imagen nueva | Etiqueta `:latest` → `kubectl rollout restart deployment <nombre>` |

## 7. Después del examen
☁️ Cloud Shell:
```bash
gcloud container clusters resize mlops-gke-cluster --node-pool default-pool --num-nodes 0 --zone us-central1-a
```
