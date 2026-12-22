# MLOps exam prep

Teoría: [THEORY_LOG.md](THEORY_LOG.md)

## Índice: tarea de examen → carpeta
| Tarea | Carpeta |
|---|---|
| Comandos Linux, `vi`, variables de entorno (`export`) | 01-linux |
| `dvc init`, `dvc add`, `dvc push`, `dvc status`, DagsHub | 02-git-dvc |
| mlflow server, runs, comparar experimentos, DagsHub | 03-mlflow |
| docker run, docker ps, docker logs, Dockerfile, Docker Hub, docker compose, volúmenes | 04-docker |
| `docker build`, `docker images`, `docker compose up`, `docker ps` | 05-docker-mlops |
| `docker logs` de la API y la web, web haciendo una predicción | 05-docker-mlops |
| API Flask `/predict`, `curl` | 05-docker-mlops |
| Dashboards de Grafana + consulta PromQL, `/metrics`, Prometheus targets | 06-prometheus-grafana |
| Despliegue en GKE, `kubectl get pods/svc`, GitHub Actions, secrets, Trivy | 07-kubernetes-gke |

## Resumen de prácticas
- **01 · Linux:** terminal, `vi` y variables de entorno. El código lee su configuración del entorno (`os.environ.get`), igual que luego harán Docker y GitHub Actions.

- **02 · Git y DVC:** git versiona el código; DVC versiona los datos con fichas `.dvc` (md5) y los sube a DagsHub.

- **03 · MLflow:** registra parámetros, métricas y modelo de cada entrenamiento; servidor local o DagsHub según MLFLOW_TRACKING_URI.

- **04 · Docker:** imágenes, contenedores, Dockerfile, Docker Hub y Compose (varios contenedores que se encuentran por nombre).

- **05 · Docker MLOps:** API Flask con el modelo + web Streamlit, cada una en su contenedor, unidas con Docker Compose (la web llama a la API por el nombre del servicio).

- **06 · Prometheus y Grafana:** la API expone /metrics (Counter por especie), Prometheus lo scrapea y Grafana lo dibuja (dashboards con PromQL).