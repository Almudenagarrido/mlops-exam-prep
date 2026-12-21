# 03 · MLflow

**PDF:** `Unit 2- Desarrollo y versionado de modelos.pdf` (pág. 8-12)
**Qué hace:** registra cada entrenamiento (run) con sus parámetros, métricas y modelo, para comparar experimentos.

## En el código (`train.py`)
- `with mlflow.start_run():` → todo lo de dentro es un run
- `mlflow.log_param("n_estimators", 100)` → parámetro (lo que eliges)
- `mlflow.log_metric("accuracy", accuracy)` → métrica (lo que mides)
- `mlflow.sklearn.log_model(model, "random-forest-model", skops_trusted_types=["sklearn.tree._tree.Tree"])` → guarda el modelo como artefacto

## Comandos en orden
```bash
# Terminal 1: servidor local
mlflow server --backend-store-uri sqlite:///mlflow.db --default-artifact-root ./mlruns --port 5000
# Terminal 2: entrenar contra el servidor local
export MLFLOW_TRACKING_URI=http://127.0.0.1:5000
python train.py
# UI: http://127.0.0.1:5000 → marcar runs → Compare

# MLflow remoto en DagsHub (mismo código, otras variables)
export MLFLOW_TRACKING_URI=https://dagshub.com/USUARIO/REPO.mlflow
export MLFLOW_TRACKING_USERNAME=USUARIO
export MLFLOW_TRACKING_PASSWORD=TOKEN
python train.py
# DagsHub → repo → pestaña Experiments
```

## Qué cambiar si me piden…
- Otro parámetro: cambiarlo en el modelo **y** en `log_param` (los dos sitios).
- Otra métrica: `mlflow.log_metric("nombre", valor)`.
- Otro servidor: solo cambiar `MLFLOW_TRACKING_URI`.

## Errores típicos
- `404` en `/runs/create` → el servidor aún estaba arrancando; repetir.
- `Untrusted types found ... sklearn.tree._tree.Tree` → añadir `skops_trusted_types=["sklearn.tree._tree.Tree"]` en `log_model`.
- Run que no aparece → estás mirando otro servidor (local vs DagsHub): revisa `MLFLOW_TRACKING_URI`.