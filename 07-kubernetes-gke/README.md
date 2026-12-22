# 07 · Kubernetes en GKE con GitHub Actions y Trivy

**PDFs:** `Unit 4 - Práctica Kubernetes-1.pdf` (pág. 4-16) · `Unit 5- Práctica Security Images Scanning-2.pdf` (pág. 3-5)
**Qué hace:** cada `git push` lanza un pipeline que construye las imágenes, las escanea con Trivy (si hay CVE CRITICAL, para), las sube a `gcr.io` y las despliega en GKE.

## Archivos (raíz del repo)
- `.github/workflows/gke.yaml`: el pipeline (auth GCP → build → Trivy → push → `kubectl apply` → `rollout restart`)
- `api-deployment.yaml`: Deployment de la API (1 réplica, imagen `gcr.io/<PROJECT_ID>/mlops-api:latest`, puerto 5000 llamado `metrics`)
- `api-service.yaml`: Service **ClusterIP** (solo interno), puerto 5000
- `web-deployment.yaml`: Deployment de la web, `API_URL=http://mlops-api-service:5000/predict`
- `web-service.yaml`: Service **LoadBalancer** (IP pública), 80 → 8501
- `requirements-app.txt`: dependencias mínimas de las imágenes (sin mlflow/dvc → menos CVEs para Trivy)
- `model.pkl`: subido con `git add -f` (el Dockerfile lo copia)

## Pasos en orden
1. Google Cloud (consola): habilitar Kubernetes Engine API y Artifact Registry API. Service account con roles Kubernetes Engine Admin, Artifact Registry Administrator y Editor → clave JSON.
2. ☁️ Cloud Shell: clúster
   ```bash
   gcloud config set project project-c6924275-1d5c-49cb-b1b
   gcloud container clusters create mlops-gke-cluster --zone us-central1-a --num-nodes 2
   # si ya existe con 0 nodos:
   gcloud container clusters resize mlops-gke-cluster --node-pool default-pool --num-nodes 2 --zone us-central1-a
   ```
3. 🐙 GitHub → Settings → Secrets and variables → Actions:
   - Secret `GCP_SA_KEY` (JSON entero)
   - Variables `GCP_PROJECT_ID`, `GKE_CLUSTER`, `GKE_ZONE`
4. 💻 `git push` → 🐙 Actions en verde.
5. ☁️ Comprobar:
   ```bash
   gcloud container clusters get-credentials mlops-gke-cluster --zone us-central1-a
   kubectl get nodes
   kubectl get pods        # Running 1/1
   kubectl get svc         # EXTERNAL-IP del mlops-web-service
   ```
   🌐 `http://<EXTERNAL-IP>` → predicción.

## Conceptos
- **Deployment**: mantiene N réplicas de un pod vivas (si una muere, crea otra). `selector.matchLabels` = `template.labels`.
- **Service ClusterIP**: dirección interna estable; la web llama a la API por el nombre del Service.
- **Service LoadBalancer**: Google crea un balanceador con IP pública.
- **Secret vs variable** en Actions: el secret va cifrado y sale como `***` en los logs.
- **Trivy** con `exit-code: '1'` y `severity: 'CRITICAL'`: bloquea el push si hay vulnerabilidades críticas.
- **`rollout restart`**: con etiqueta `:latest` el manifiesto no cambia, así que hay que forzar pods nuevos para que bajen la imagen nueva.

## Errores que me pasaron
| Síntoma | Causa → arreglo |
|---|---|
| Pods `Pending`, `no nodes available to schedule pods` | Clúster con 0 nodos → `resize --num-nodes 2` |
| Pipeline falla en 0 s: `must specify exactly one of "workload_identity_provider" or "credentials_json"` | Falta el secret `GCP_SA_KEY` |
| Trivy: `orjson ... CRITICAL` → exit code 1 | mlflow/dvc dentro de la imagen → `requirements-app.txt` mínimo |
| Cluster `Already exists` (409) | Ya estaba creado → reutilizarlo |

## Después del examen
```bash
gcloud container clusters resize mlops-gke-cluster --node-pool default-pool --num-nodes 0 --zone us-central1-a
```
