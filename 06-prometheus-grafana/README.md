# 06 · Prometheus y Grafana

**PDFs:** `Unit 7 - Práctica Prometheus_Grafana.pdf` (pág. 3-5) · `Unit 7 - Práctica Observabilidad de Modelos.pdf` (pág. 5-8)
**Qué hace:** Prometheus pregunta cada 5 s a los servicios por `/metrics` (scrape) y guarda las series temporales; Grafana las dibuja.

## Archivos (raíz del repo)
- `docker-compose.yml`: añade los servicios `prometheus` (9090) y `grafana` (3000, admin/admin)
- `prometheus.yaml`: a quién preguntar (`scrape_configs`: jobs `prometheus` y `mlops-api`)
- `grafana-provisioning/datasources/prometheus.yaml`: crea solo el data source `http://prometheus:9090`
- `app.py`: `Counter('iris_prediction_count', ..., ['species'])` + ruta `/metrics` + `.labels(species=...).inc()`
- `requirements.txt`: `prometheus-client`

## Comandos en orden
```bash
docker build -t almudena789/mlops-api .          # tras cambiar app.py
docker compose up -d --force-recreate
# 30 predicciones
for i in $(seq 1 10); do
  curl -s -X POST -H "Content-Type: application/json" -d '{"features": [5.1, 3.5, 1.4, 0.2]}' http://localhost:5000/predict
  curl -s -X POST -H "Content-Type: application/json" -d '{"features": [6.0, 2.9, 4.5, 1.5]}' http://localhost:5000/predict
  curl -s -X POST -H "Content-Type: application/json" -d '{"features": [6.9, 3.1, 5.8, 2.2]}' http://localhost:5000/predict
done
curl -s http://localhost:5000/metrics | grep iris
```
- Prometheus: http://localhost:9090 → Status → Targets (todos UP)
- Grafana: http://localhost:3000 (admin/admin) → Dashboards → New → Add visualization → Prometheus → **Code**

## Dashboards (captura del examen: panel + consulta PromQL)
| Dashboard | PromQL | Tipo |
|---|---|---|
| Prometheus server uptime | `up{instance="prometheus:9090"}` | Time series |
| Predicciones IRIS | `iris_prediction_count_total{instance="mlops-api:5000"}` | Time series |

- `up` = 1 si el target responde, 0 si está caído.
- `{etiqueta="valor"}` filtra por etiqueta. El `Counter` añade el sufijo `_total`.

## Qué cambiar si me piden…
- **Otro puerto de la API** (p. ej. 5500): target en `prometheus.yaml` (`mlops-api:5500`) y el `instance` de la consulta.
- **Otra métrica**: crearla en `app.py` (Counter, Histogram para latencia, Gauge), rebuild y consultarla por su nombre.

## Errores típicos
- Data source sin URL → el archivo no está en `grafana-provisioning/datasources/` (la carpeta que monta el compose). Moverlo + `docker compose restart grafana`.
- Login de Grafana pide correo → estás en grafana.com; usa `localhost:3000` con admin/admin.
- `container name "/grafana" is already in use` → `docker rm grafana prometheus`.
- La métrica no aparece → falta rebuild de la API o `--force-recreate`; mira Targets.
- Línea casi invisible → cambia el rango de tiempo a "Last 5 minutes".