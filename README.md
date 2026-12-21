# MLOps exam prep

Teoría: [THEORY_LOG.md](THEORY_LOG.md)

## Índice: tarea de examen → carpeta
| Tarea | Carpeta |
|---|---|
| Comandos Linux, `vi`, variables de entorno (`export`) | 01-linux |
| `dvc init`, `dvc add`, `dvc push`, `dvc status`, DagsHub | 02-git-dvc |
| mlflow server, runs, comparar experimentos, DagsHub | 03-mlflow |

## Resumen de prácticas
- **01 · Linux:** terminal, `vi` y variables de entorno. El código lee su configuración del entorno (`os.environ.get`), igual que luego harán Docker y GitHub Actions.

- **02 · Git y DVC:** git versiona el código; DVC versiona los datos con fichas `.dvc` (md5) y los sube a DagsHub.

- **03 · MLflow:** registra parámetros, métricas y modelo de cada entrenamiento; servidor local o DagsHub según MLFLOW_TRACKING_URI.