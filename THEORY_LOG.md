# Theory log

Teoría de los PDFs de **teoría** que puede caer en el test, en frases cortas, con su fuente `(PDF, p. N)`.
La "teoría" que se aprende haciendo las prácticas está en [PRACTICE_LOG.md](PRACTICE_LOG.md).

Test: 20 preguntas, **pueden tener varias respuestas correctas**, solo puntúa si aciertas todas, no resta (`test-im-alumni-example.md`).

Índice: [Unit 1 · MLOps](#unit-1--mlops) · [Unit 2 · Desarrollo y versionado](#unit-2--desarrollo-y-versionado-de-modelos) · [Unit 2 · Versionado de datos](#unit-2--versionado-de-datos-y-modelos-dvc) · [Unit 2 · Herramientas (MLflow)](#unit-2--herramientas-de-gestión-y-seguimiento-mlflow) · [Unit 2 · Feature Store](#unit-2--feature-store) · [Unit 3 · CI/CD](#unit-3--cicd) · [Unit 4 · Contenedores](#unit-4--contenedores-docker) · [Unit 4 · Kubernetes](#unit-4--kubernetes) · [KServe](#kserve) · [APIs](#apis) · [Unit 5 · MLOps security](#unit-5--mlops-security) · [Unit 5 · Threat Modeling](#unit-5--threat-modeling) · [Unit 7 · Observabilidad](#unit-7--observabilidad-de-modelos)

---

## Unit 1 · MLOps
Fuente: `Unit 1 - MLOps.pdf`

**DevOps**
- DevOps = cultura/práctica de colaboración entre desarrollo y operaciones + automatizar la entrega de software y los cambios de infraestructura. Objetivo: construir, probar y liberar **rápido, frecuente y fiable** (p. 3–4).
- Agile Development + Agile in Operations = **Continuous Delivery** (p. 5).
- DevOps y MLOps **no son lo mismo**; MLOps se inspira en DevOps. Los equipos DevOps siguen siendo críticos en MLOps (p. 6, 25).

**MLOps**
- MLOps = prácticas que unifican el desarrollo de ML (ML) y la operación de sistemas de ML (Ops). "Bridge the gap between ML development and operations" (p. 7, 9).
- Retos del ML tradicional: **falta de reproducibilidad, ciclos de despliegue lentos, dificultad para escalar y mantener modelos** (p. 10).
- Beneficios: **faster time-to-market, mejor fiabilidad y rendimiento del modelo, sistemas escalables y mantenibles, mejor colaboración entre equipos** (p. 11).
- Áreas de ML Engineering (p. 8): Monitoring (accuracy, retraining, fallback, logging) · Release (versionado + registro, aprobaciones, auditoría, **A/B testing**, bandit algorithms) · CI/CD · Code development (branching, tracking de parámetros/métricas) · Code review (peer review, unit tests) · Environment config (Dev/QA/Prod, dependencias) · Artifact management (repositorios de artefactos, registro, UAT).
- MLOps incorpora **DevOps y GitOps**: Git como **single source of truth**, repetibilidad, automatización, seguridad, observabilidad (p. 15).
- Ciclo MLOps: train → validate → build → test → serve → monitor → drift/outlier detection (p. 15).
- Workflow: definir problema y métricas → recogida/limpieza de datos → feature engineering → desarrollo → entrenamiento/pipeline → validación → serving/despliegue → monitorización (p. 17).
- Cambios que pide MLOps: equipos multidisciplinares, **automatizar todo lo automatizable**, paciencia (proceso gradual), métricas con transparencia (p. 16).
- Pipeline de data science: gather → process → train → descargar modelo existente → **comparar nuevo vs existente → push si es mejor** (p. 20).

**Niveles de madurez MLOps** (p. 36)
- Level 0 Manual Process · Level 1 Continuous Integration · Level 2 Continuous Delivery · Level 3 **Continuous Training** · Level 4 Full MLOps.

**Roles / personas** (p. 12, 21–29)
- Flujo: Business leadership (set goals) → Data engineer (datos) → Data scientist (modelo) → ML engineer (integrar en la app) → App developer → IT operations (monitorizar) (p. 12).
- **Data Scientist**: arquitecto del modelo; experimenta. Puede reentrenar con datos adversarios para mejorar frente a ataques (p. 21).
- **ML Engineer**: puente entre prototipo y producción; optimiza, empaqueta, integra; usa versionado, CI/CD y monitorización (p. 22).
- **Wall of confusion**: el traspaso "por encima del muro" entre equipos (ej.: pasar un **Jupyter notebook** al MLE para que lo ponga en producción; un notebook no es una aplicación) (p. 23–24).
- **DevOps engineer**: infraestructura, automatización y monitorización; suelen ser el equipo de plataforma (p. 25).
- **Business stakeholders / PM**: definen objetivos y requisitos, vigilan rentabilidad (p. 27).
- "Better together": desarrollo colaborativo, CI/CD, **monitorización (data drift, model decay)**, **governance y compliance** (p. 28).
- **"Who holds the pager?"**: cuando un modelo falla, no se trata de culpar, sino de tener roles y **escalado bien definidos**; reentrenar no es tarea de madrugada → automatización (p. 30–31).

**ML Toolkits y Kubeflow**
- MLT (ej. **Kubeflow**) = base común de herramientas para todas las personas (p. 32).
- **SageMaker / Vertex**: muy integrados con **su** cloud (abstraen infraestructura). **Flyte / Kubeflow**: poco acoplados al cloud para evitar **lock-in** (ej. object store S3, GCS o **MinIO**) (p. 33–34).
- Los MLT dan **versionado y tracking** de modelos (reproducibilidad) y **extensibilidad** (plugins, operadores) (p. 35).
- Kubeflow lleva a ML los conceptos DevOps de **composability, portability y scalability** (p. 37–39).
- Componentes de Kubeflow: **Central Dashboard, Notebooks, Pipelines, Katib, Training Operator** (p. 40).
- Kubeflow corre sobre **Kubernetes** y usa servicios cloud como endpoints (ej. Cloud SQL proxy en GCP en vez de MySQL en el clúster) (p. 41).
- Central Dashboard: namespaced; **RBAC de Kubernetes e Istio** separan equipos (p. 42). Notebooks: Jupyter, RStudio o VS Code (p. 43).

**Model serving**
- Herramientas de serving: **NVIDIA Triton, TensorFlow Serving, Seldon Core, KServe** (p. 45).
- KServe = **CRD de Kubernetes** para servir modelos de cualquier framework (TensorFlow, XGBoost, scikit-learn, PyTorch, ONNX) (p. 45).
- Models as a Service: el modelo es parte de la app; puede ir **embebido o servido por un endpoint**; desplegable en **A/B o canary** (p. 46).
- Antes se hacía a mano con **Flask, Django o FastAPI**: cargar modelo, endpoints, validación, concurrencia, seguridad, errores, despliegue, monitorización. KServe lo abstrae (**serverless y framework-agnostic**) (p. 47).
- "Un **InferenceService** es a un modelo lo que un **pod** es a un contenedor" (p. 48).
- Capas: Compute cluster (GPU/TPU/CPU) → Kubernetes → **Knative + Istio (capa serverless, opcional)** → KServe (pre-process, predict, post-process, explain, monitor) (p. 49).

**Trampas típicas del test**
- MLOps ≠ DevOps (se inspira en él).
- Continuous Training es el nivel 3, no el 1.
- Kubeflow evita lock-in; SageMaker/Vertex se atan a su cloud.

---

## Unit 2 · Desarrollo y versionado de modelos
Fuente: `Unit 2- Desarrollo y versionado de modelos.pdf` (es sobre todo el enunciado de las prácticas 02 y 03; detalle en PRACTICE_LOG)
- Temario: gestión de código (Git, GitHub/GitLab/Bitbucket, flujos **GitFlow y Trunk-Based Development**), versionado de datos y modelos, herramientas de seguimiento (MLflow) (p. 1).
- Herramientas del entorno: **Git** (código), **Docker** (contenedores), **DVC** (datos), **Conda** (entornos/dependencias), GitHub y **DagsHub** (p. 3).
- `dvc add` **mueve el archivo real a la caché de DVC** y crea un `.dvc` pequeño que Git sí rastrea (p. 6).
- En DagsHub, **el bucket S3 y el remoto DVC son distintos**: en el explorador del S3 no ves lo subido con DVC (p. 7).
- `mlflow server --backend-store-uri sqlite:///mlflow.db --default-artifact-root ./mlruns --port 5000` → UI en `http://127.0.0.1:5000`; botón **Compare** para comparar runs (p. 9–10).

---

## Unit 2 · Versionado de datos y modelos (DVC)
Fuente: `Unit 2 - Versionado de datos y modelos.pdf`

- Problema: el código lo gestiona Git, pero **datos** (grandes, cambiantes) y **modelos** (binarios pesados) no caben en Git. Preguntas sin respuesta sin DVC: ¿con qué datos se entrenó la v1.2? ¿qué hiperparámetros? ¿cómo reproduzco lo de hace 2 meses? (p. 2).
- **DVC** (Data Version Control): open source, para proyectos de ML; versiona **datos, modelos y pipelines**; trabaja **junto a Git** (Git = código, DVC = datos/modelos guardados fuera) (p. 3–4).
- DVC **no copia** el archivo grande en Git: crea un **archivo de metadatos `.dvc`** que apunta al real (con su hash); ese `.dvc` sí va a Git (p. 4).
- Flujo básico (p. 5): `dvc init` → `dvc add data/dataset.csv` (crea `data/dataset.csv.dvc`) → `git add data/.gitignore data/dataset.csv.dvc` → `dvc push` (sube al remoto) → `dvc pull` (baja del remoto).
- Reproducibilidad: Git (código) + DVC (datos) + parámetros = **instantánea completa**; `dvc repro` reentrena y obtiene el mismo resultado (p. 6).
- Pipelines: DVC define etapas y dependencias; **`dvc repro` solo ejecuta las etapas cuyas entradas (código o datos) han cambiado** (p. 7).
- **DVC vs Git**: complementarios, no competidores. **DVC vs MLflow**: DVC = versionado y reproducibilidad; MLflow = seguimiento de experimentos (métricas, artefactos); **se pueden usar juntos**. DVC se integra con **cualquier remoto (S3, GCS, Azure Blob…)** sin infraestructura compleja (p. 8).
- DVC en MLOps: **trazabilidad**, colaboración, base de **CI/CD** de modelos, acelera la experimentación (p. 9).
- Comandos (p. 10–11):
  - `dvc init` inicializa · `dvc add` empieza a versionar (crea `.dvc`) · `dvc push` sube al remoto · `dvc pull` baja del remoto
  - `dvc status` muestra cambios en datos/modelos, **indica si hace falta `dvc add` o `dvc repro`**
  - `dvc repro` re-ejecuta solo etapas cambiadas · `dvc get <url> <ruta>` descarga sin clonar el proyecto · `dvc unprotect` permite editar un archivo versionado · `dvc checkout` cambia a la versión de datos que marca el `.dvc` actual de Git
- Diagramas Git ↔ DVC (p. 12–14): `dvc add` → archivo a **DVC cache** + `train.dvc` y `.gitignore` en local · `git add` → staging · `dvc push` → **DVC remote** · `git push` → GitHub · para recuperar: `git fetch`/`git checkout` + `dvc fetch`/`dvc checkout`.
- **DagsHub**: plataforma tipo GitHub para data science sobre Git + DVC; trae **remoto DVC integrado**, visualiza datos/diffs/pipelines, soporta **MLflow** (p. 15–19). Workflow: `git init` → `dvc init` → `dvc add` → `git add/commit` (código y `.dvc`) → `git push` + `dvc push` (p. 17).

**Trampas típicas del test**
- El `.dvc` es un **puntero con hash (MD5)**, no guarda el dato (test-diciembre-2025, preg. 1).
- `dvc commit` actualiza la caché local con lo del workspace; `dvc push` sube al remoto (preg. 2 del test; `dvc commit` no aparece en las diapositivas).
- `dvc status` → "out of date" = el archivo físico cambió y no coincide con el hash del `.dvc` (preg. 19).
- Ventajas DVC sobre Git: **pipelines (DAGs)** y **soporte nativo de almacenamiento cloud** (preg. 4).

---

## Unit 2 · Herramientas de gestión y seguimiento (MLflow)
Fuente: `Unit 2 - Herramientas de gestión y seguimiento.pdf`

- Retos sin herramientas: experimentación sin control, falta de reproducibilidad, despliegue complicado (p. 2), falta de trazabilidad ("caja negra"), entornos inconsistentes ("**infierno de dependencias**") (p. 5–7).
- **MLflow**: plataforma open source para **todo el ciclo de vida de ML**; **4 componentes modulares** (p. 3–4):
  1. **Tracking**: registra y compara métricas, parámetros y artefactos; UI para comparar runs (p. 4–5, 8).
  2. **Projects**: empaqueta el código de forma reproducible con un archivo **`MLproject`** (nombre, dependencias `conda.yaml` o `requirements.txt`, comandos de entrada); se ejecuta con **`mlflow run .`** (p. 6, 9).
  3. **Models**: **formato universal** de modelo (`mlflow.<flavor>.save_model()`); desplegable como servidor REST, Azure ML, SageMaker (p. 10).
  4. **Model Registry**: repositorio central; **cada registro = nueva versión**; etapas **Staging, Production, Archived** (p. 4, 11).
- MLflow en MLOps: trazabilidad, reproducibilidad (Projects), colaboración, paso a producción (Models + Registry) (p. 12).
- Comandos CLI (p. 13–14):
  - `mlflow ui` → UI; se ejecuta donde está la carpeta **`mlruns`**
  - `mlflow run <path>` → ejecuta un proyecto (busca `MLproject`)
  - `mlflow models serve -m "runs:/<run_id>/model"` → servidor REST local
  - `mlflow models build-docker -m "runs:/<run_id>/model" -n <imagen>` → imagen Docker del modelo
- API Python (p. 8, 15–16): `mlflow.start_run()` · `log_param()` · `log_metric()` · `log_model()` · `log_artifact()` (archivo: gráfico, dataset pequeño) · `register_model()` (nombre + versión) · `MlflowClient().transition_model_version_stage()` (None → Staging → Production) · `mlflow.pyfunc.load_model("models:/<nombre>/Production")`.

**Trampas típicas del test**
- Son **4** componentes (Tracking, Projects, Models, Registry). Las etapas son del **Registry**.
- Reproducibilidad del **entorno** = Projects; trazabilidad de **experimentos** = Tracking.

---

## Unit 2 · Feature Store
Fuente: `Unit 2 - Features store-1.pdf` (teoría) y `Unit 2 - Feature Store - Feast.pdf` (práctica 09)

- Por qué un Feature Store: **descubrimiento** (no se sabe qué features existen), **consistencia** (la feature de training puede no ser igual a la de producción), **producción** (servir con baja latencia), **duplicación**, **time-to-model** (p. 2).
- Idea: tratar las features como **producto compartido**: descubrimiento · versionado · consistencia · acceso online/offline (p. 3).
- Feature = variable calculada asociada a una **entidad**. **Entity** = "quién" (cliente, driver…). **Timestamp** = cuándo era válido el valor → **clave para evitar data leakage** (p. 4).
- Arquitectura Feast: Data sources → Feature Repository (entities, FeatureViews, services) → **Registry** → **Offline Store** (histórico para training) y **Online Store** (últimos valores, baja latencia); **Materialization = Offline → Online** (p. 6).
- Componentes (p. 7): **Entity** (clave de unión) · **DataSource** (batch o streaming) · **FeatureView** (definición lógica de un conjunto de features) · **FeatureService** (grupo de features que consume un modelo/versión) · **Registry** (metadatos, descubrimiento) · **Offline Store** · **Online Store**.
- **Feast no sustituye a tu plataforma de datos** (ni data lake, ni ETL/ELT, ni model serving) (p. 7, 17).
- **Point-in-time correctness**: joins temporales para que no se cuele una feature calculada **después** del evento → training reproducible y menos **training/serving skew**. API: **`get_historical_features()`** (p. 8).
- Offline/historical: training, batch scoring, point-in-time joins → `get_historical_features()`. Online/real-time: inferencia, último valor, baja latencia → **`get_online_features()`** (p. 9).
- **Materialize** carga al online store; **materialize incremental** solo el intervalo nuevo desde la última vez (p. 10).
- **Feature Service = contrato versionado** de features del modelo: versionar el conjunto, reproducir training/serving, menos acoplamiento, **A/B testing y rollback** (p. 11).
- CI/CD de features: Git (definiciones) → CI (validar) → **`feast apply`** (registra) → Registry → Materialize. PR para cambios, promoción dev → stage → prod, materialización programada con **Airflow/Dagster** (p. 14).
- Fortalezas: reutilización, training/serving consistency, point-in-time, online+offline, open source. Limitaciones: **complejidad operacional, excesivo para proyectos pequeños, UI secundaria frente a SDK/CLI**, gobernanza, compatibilidad variable por provider (p. 17).
- Más allá de tabular: embeddings de imagen/texto; vector DB / RAG (Milvus, Pinecone, PGVector) (p. 18).
- Esquema (p. 5): Offline store ej. **parquet, BigQuery**; Online store ej. **Redis, DynamoDB**; fuentes batch (Snowflake, BigQuery) y streaming (**Kafka, Kinesis**). Utilidad: consistency, reuse, discovery, point-in-time correctness, scalability.
- Del PDF de la práctica: feature store = repositorio centralizado; aporta **consistencia, reutilización y gobernanza** (versionado y control de acceso). Online store típico **Redis**; offline típico **BigQuery**; integra con **Kafka** (`Feature Store - Feast.pdf`, p. 2). En la práctica el online store es **SQLite**; **Push Source** = actualización online en tiempo real (stream) (p. 7–8).

**Trampas típicas del test**
- Online = **último valor, baja latencia**; Offline = **histórico** (training, batch scoring).
- Materialization va de **offline a online**, no al revés.

---

## Unit 3 · CI/CD
Fuente: `Unit 3 - Integración y despliegue continuo.pdf` (teoría) y `Unit 3 - CI CD.pdf` (práctica 08)

**Conceptos**
- **CI (integración continua)**: detectar errores **lo antes posible**; automatizar pruebas al integrar cambios en la rama principal. Flujo: check-in → repo → CI server (build → test → result) (p. 2–3).
- **Continuous Delivery**: extensión de CI; el código está **listo para desplegarse en cualquier momento**; **requiere CI**; el paso a producción necesita **aprobación manual** (p. 4–5).
- **Continuous Deployment**: igual pero **sin aprobación manual**: publica automáticamente toda build correcta (p. 5).
- Beneficios CI: detección temprana, menos errores, transparencia (notificaciones), eficiencia (p. 6). Beneficios CD: menos riesgo (sin error humano), menos coste, más frecuencia (p. 7).
- Costes CI: escribir tests automáticos, servidor de pruebas, **fusionar a menudo**. Costes CD: CI sólido, cultura de tests de máxima calidad, documentación al día, experiencia (p. 8–9).
- Ciclo DevOps (∞): plan → code → build → test → release → deploy → operate → monitor (p. 10).

**GitHub Actions**
- Plataforma CI/CD **integrada en GitHub**; workflows en **YAML**; se disparan por eventos (push, pull request…), **manualmente o por programación**; compatible con contenedores; jobs en paralelo (p. 11, 15).
- Jerarquía: **Workflow → Job → Step → Action**; **Runner** = máquina donde se ejecuta (p. 12–13).
- Cada job corre en **su propio runner** (VM o contenedor); jobs **secuenciales o en paralelo** (p. 14).
- Los workflows van en **`.github/workflows/`**; un repo puede tener varios (p. 15).
- Sintaxis (p. 16–18): `name` (opcional) · `on: [push]` (evento; filtrar con `branches`) · `jobs:` · nombre del job (**obligatorio**) · `runs-on: ubuntu-latest` (o windows-latest, macos) · `steps:` · `uses: actions/checkout@v2` (**obligatorio para tener el código en el runner**) · `with:` (parámetros) · `run:` (ejecuta un comando).
- GitHub Actions en **GitOps**: automatiza despliegues, valida antes de producción, **trazabilidad y auditoría** (todo queda en Git), integración cloud, seguridad vía **Pull Requests** (p. 19–20).
- Seguridad: **secretos cifrados** (`secrets.GITHUB_TOKEN`), **limitar permisos** (read/write), **revisión manual en PR** (required reviewers) (p. 21).
- Herramientas GitOps: **ArgoCD** (despliegues en Kubernetes), **DagsHub** (MLOps), **Terraform** (infraestructura como código) (p. 22).

**CML (Continuous Machine Learning)**
- Open source para integrar modelos de ML en CI/CD: automatiza **entrenamiento, evaluación y despliegue** (p. 23).
- **GitOps para ML** (Git como única fuente de verdad), integración con GitHub Actions, **reportes visuales en los pull requests** (p. 24).
- `cml comment` publica métricas y gráficos en el PR (p. 25).
- CML + **MLflow** (registra métricas/modelos) + **DagsHub** (datos + experimentos) + **DVC** (descarga los datos correctos en el workflow; repo ligero) (p. 26–28).

**De la práctica** (`Unit 3 - CI CD.pdf`)
- Workflow en `.github/workflows/cml.yaml`, `on: [push, pull_request]`, actions `iterative/setup-dvc`, `actions/setup-python`, `actions/cache` (caché DVC), `iterative/setup-cml` (p. 6–7).
- Credenciales en **GitHub secrets** (`DAGSHUB_API_KEY`, `DAGSHUB_USERNAME`, `MLFLOW_TRACKING_URI`), usadas como `${{ secrets.X }}` (p. 5–7).
- `MLFLOW_TRACKING_URI` como **variable de entorno** decide qué servidor MLflow usar (DagsHub o local `http://127.0.0.1:5000`) (p. 4–5).
- `dvc.yaml`: `stages` con `cmd`, `deps`, `outs`, `metrics`, `params`; `params.yaml` con `train.n_estimators`. En el workflow se ejecuta **`dvc repro`** (p. 10–11).

**Trampas típicas del test**
- Delivery = con aprobación manual; Deployment = automático.
- `secrets` se **enmascaran en los logs** (`***`); `vars` son visibles (test-diciembre-2025, preg. 10; no está en las diapositivas).
- GPU en Actions → **self-hosted runners** (preg. 11; no está en las diapositivas).

---

## Unit 4 · Contenedores (Docker)
Fuentes: `Unit 4 - Contenedores.pdf` (texto, "Cont.") y `Unit 4 - Containers.pdf` (diapositivas, "Cont-slides")

**Qué es un contenedor**
- Contenedor = **proceso encapsulado** con sus dependencias de ejecución; sus librerías son independientes de las del host; lo demás lo da el **kernel del host** → compacto, arranca y para rápido (Cont., p. 1).
- Usa funciones del kernel Linux: **namespaces** (aislar procesos entre sí y del host) y **cgroups** (gestión de recursos: CPU, memoria) (Cont., p. 1; Cont-slides, p. 2).
- El entorno dentro es **Linux** aunque el host no lo sea (en otros SO se virtualiza) (Cont., p. 1).
- Origen: **chroot** → **OCI (Open Container Initiative)**, que define estándares. Un contenedor OCI no depende de un motor concreto (Docker y **Podman** son intercambiables) (Cont., p. 1–3).
- **Efímeros por defecto**: el motor borra la capa de escritura al eliminar el contenedor (Cont., p. 1).

**Imagen vs instancia**
- **Imagen**: datos **inmutables** que definen app + librerías. **Contenedor (instancia)**: la imagen **en ejecución**, con red, almacenamiento… Una imagen → muchas instancias, en varios hosts (Cont., p. 2; Cont-slides, p. 10).

**VM vs contenedor**
- VM: **cada una con su SO** (guest OS) sobre un **hipervisor** (KVM, Xen, VMware, Hyper-V); GB. Contenedor: **comparte el kernel**, solo binarios y librerías; **MB**, arranca más rápido; el equivalente al hipervisor es el **motor de contenedores** (Docker, Podman) (Cont., p. 2; Cont-slides, p. 3).
- **VM preferible** si necesitas **hardware dedicado**, un **SO no Linux** o **otro kernel** (Cont., p. 2).
- Las VM rara vez son interoperables entre hipervisores; los contenedores OCI sí (Cont., p. 3).
- Orquestadores: **Kubernetes**, **Red Hat OpenShift** (RHOCP gestiona contenedores y VMs) (Cont., p. 3).

**Ventajas y retos** (Cont-slides, p. 4–7)
- Ventajas: **ligereza** (nginx:alpine ≈ 15 MB), **repositorios y repetibilidad** (Dockerfile), **orquestación** (monitorización, despliegue, autoescalado), entornos locales de desarrollo, entornos de pruebas con autoescalado.
- Retos: **dificultad** (migrar apps enteras aumenta mantenimiento) y **seguridad**: **compartir kernel** → una vulnerabilidad en él **afecta a todos los contenedores**.

**Capas**
- Imágenes **inmutables y en capas**; cada capa = **diff** del sistema de archivos (Cont., p. 4).
- Al arrancar se crea una **capa de contenedor** efímera de lectura-escritura encima; lo creado ahí es **volátil**; cada contenedor tiene la suya (aislamiento) (Cont., p. 4–5).
- Para datos persistentes (ej. bases de datos) → **almacenamiento persistente / volúmenes** (Cont., p. 5; Cont-slides, p. 10).
- Sistema de archivos **copy-on-write (COW)**; **RUN, COPY y ADD crean capas** (blobs) (Cont., p. 12).
- **Caché de capas**: solo se reconstruye desde la capa que cambia. Truco: `COPY requirements/package.json` → `RUN install` → `COPY src` así cambiar el código no reinstala dependencias (Cont., p. 12–13).
- **Reducir capas** encadenando con `&&` y `\` en un solo `RUN` → imágenes más pequeñas, pero más difícil depurar y cachear (Cont., p. 13).

**Ciclo de vida** (Cont., p. 5, figura)
- Imagen: `pull`/`push` (registry ↔ local), `rmi` (borrar imagen), `commit` (contenedor → imagen).
- Contenedor: `create` → stopped · `run` → running · `start`/`stop`/`kill`/`restart` · `pause`/`unpause` · `exec` · `rm` (parado) / `rm -f` (en marcha) · si sale o hay **OOM killed** → **restart policy**.
- `docker image inspect` / `podman inspect` → JSON con red, env, estado, puertos, volúmenes, capas (Cont., p. 6–9).

**Instrucciones del Dockerfile / Containerfile** (Cont., p. 9–12)
- `FROM` imagen base (decide distro, gestor de paquetes, tamaño…) · `WORKDIR` directorio de trabajo · `COPY` copia del **contexto de compilación** · `ADD` como COPY + **URLs y descomprime tar** (se prefiere COPY) · `RUN` ejecuta y crea capa · `ENTRYPOINT` ejecutable al arrancar · `CMD` argumentos por defecto para ENTRYPOINT.
- **ENTRYPOINT y CMD no se ejecutan al construir**, sino al arrancar el contenedor.
- `USER` cambia de usuario → **buena práctica: no usar root** · `LABEL` metadatos · **`EXPOSE` solo documenta el puerto, no lo publica en el host** · `ENV` variables de entorno · `ARG` variables **de compilación** · `VOLUME` datos fuera del contenedor.
- Nombre de imagen `nombre:tag`; sin tag → **`latest`**; buena práctica poner tags además de latest porque latest puede cambiar (Cont., p. 12).

**Arquitectura Docker** (Cont-slides, p. 9–14)
- **Images** (archivo inerte e inmutable, como una ISO) · **Dockerfile** (instrucciones) · **Containers** (imagen en funcionamiento) · **Registry** (repositorio de imágenes; **Docker Hub** gratis) · **Volumes** (persisten más allá del contenedor).
- **Docker Swarm** (clúster de hosts Docker) · **Docker Compose** (varios contenedores agrupados) · **Kubernetes** (de Google) · **OpenShift** (Kubernetes con soporte Red Hat).
- **docker-compose.yml**: `version`, `services`; **el nombre del servicio crea una entrada DNS interna**; `docker compose up` / `docker compose down` (Cont-slides, p. 15–16).

**Trampas típicas del test**
- `EXPOSE` **no** abre el puerto en el host (eso es `-p` / `ports:`).
- Comunicar contenedores en Compose → usar el **nombre del servicio** (`http://mlflow:5000`) (test-diciembre-2025, preg. 12).
- Persistir en el host → **bind mount** `- ./models:/app/models` (preg. 20).
- Logs en tiempo real en Compose → `docker compose logs -f <servicio>` (preg. 14).
- Imagen base no verificada → riesgo de **malware/backdoors** (preg. 7).

---

## Unit 4 · Kubernetes
Fuente: `Unit 4 Kubernetes.pdf` (y `Unit 4 - Containers.pdf`, p. 18–22, "Cont-slides")

**Por qué y qué es**
- Retos DevOps con muchos contenedores: escalar, conflictos de puertos, varios hosts, fallos de un host, mantenerlos vivos, actualizarlos, saber dónde están (p. 2).
- Kubernetes (**K8s**, griego "timonel"): **orquestador** de contenedores **open source**, escrito en **Go**, iniciado por **Google en 2014**, hoy en la **CNCF**; automatiza despliegue, escalado y operación; **multi-cloud y bare-metal**; "manage **applications**, not machines" (p. 3–5).
- Beneficios: **portable, extensible, self-healing**; despliegues rápidos, escalar fácil, usar solo los recursos necesarios (p. 5). Infraestructura **centrada en contenedores** (no en hosts) (p. 6). Corre sobre Linux; bare metal, VMs, cloud, OpenStack (p. 7).
- Ofrece agrupación de contenedores, **load balancing, escalado y self-healing** (Cont-slides, p. 18).

**Declarativo vs imperativo** (p. 8–11)
- Imperativo: das los pasos; si se interrumpe, empiezas de cero. **Declarativo**: describes el estado deseado; el sistema calcula el **diff** y hace solo lo que falta.
- En K8s todo se crea desde un **`spec`** (estado deseado); los **controllers reconcilian** el estado actual con el spec. Para cambiar algo, cambias el spec.

**Arquitectura**
- **Master / control plane** (Cont-slides, p. 20; p. 25): **etcd** (almacén clave-valor distribuido del estado del clúster), **kube-apiserver** (punto principal de gestión), **kube-controller-manager** (replicación, controllers), **kube-scheduler** (reparte pods en nodos según recursos).
- **Node** (worker, VM o física): ejecuta pods; cada nodo tiene **kubelet** (comunica con el master, gestiona pods), **container runtime** (Docker, rkt: descarga imagen y ejecuta) y **kube-proxy** (red/puertos por nodo) (p. 13–14, 25; Cont-slides, p. 21).
- Nodo: direcciones HostName, **ExternalIP**, **InternalIP**; condición **Ready**; si Ready está Unknown/False más del **pod-eviction-timeout (5 min por defecto)** se desalojan sus pods; el **Node Controller** marca Unknown a los **40 s** sin heartbeat (p. 16–20).
- **kube-dns**: resuelve servicios por nombre (p. 25, 64).

**Objetos**
- **Pod**: unidad mínima de ejecución y de **scheduling**; **uno o más contenedores** que **viven y mueren juntos** y comparten **IP, red, volúmenes, secrets, labels**. Solo juntar contenedores en un pod si están **muy acoplados** (p. 14, 21–24).
- **Manifest**: YAML con el **estado deseado**: `apiVersion`, `kind`, `metadata` (name, labels), `spec` (p. 21, 26).
- **ReplicationController / ReplicaSet**: garantiza **N réplicas** siempre; si sobran mata, si faltan crea; reemplaza pods que fallan → úsalo **aunque sea un solo pod** (p. 27–29).
- **Deployment**: abstrae el scheduling de pods; contiene spec de pod, contenedor y **réplicas** (ReplicaSet = cuántas instancias) (p. 30, 59).
- **Service**: endpoint de red **estable** (IP virtual + DNS) para un grupo de pods; se asocia a los pods por **label selector**; hace de **load balancer** (p. 31–33, 64). Se crea con YAML o `kubectl expose`.
- **Tipos de Service** (p. 33, 65–66):
  - **ClusterIP** (por defecto): IP interna, **solo accesible dentro del clúster**.
  - **NodePort**: puerto en **todos los nodos**, rango **30000–32767**.
  - **LoadBalancer**: balanceador **externo** del proveedor cloud (crea un NodePort por debajo). ← el que usamos en GKE para la web/API.
  - **ExternalName**: mapea a un nombre DNS (CNAME), sin IP ni puerto.
- **Persistent Volumes**: **el admin los provisiona (PV), los usuarios los reclaman (PVC)**; el pod monta el PVC como volumen (GCE PD, AWS, NFS, GlusterFS) (p. 35).
- **ConfigMap**: separa la **configuración** de la imagen; se usa como variables de entorno o volumen (p. 36–37).
- **Secret**: pequeños datos **sensibles** (passwords, tokens, claves SSH); más seguro que ponerlos en el pod o en la imagen; se usan como volumen o al hacer pull de imágenes; valores en **Base64** (**codificado, no cifrado**) (p. 38–41).
- **Labels**: clave/valor para **seleccionar y agrupar** objetos (ej. `App: Cool, Env: Prod, Version: 2.0`); no son únicos; **label selector** = primitiva de agrupación (equality-based y set-based; coma = AND) (p. 43–50).
- **Annotations**: metadatos **no identificativos**; **no sirven para seleccionar** (p. 42).
- GPU: `resources.limits: nvidia.com/gpu: 1` + `nodeSelector` (p. 51).
- **StatefulSet**: para apps **con estado**; pods **no intercambiables** con identidad **estable** (red y almacenamiento persistentes), despliegue **ordenado**; necesita **Headless Service**; al borrarlo **no borra los volúmenes**. Para apps sin estado → **Deployment/ReplicaSet** (p. 71–75).

**Gobierno y seguridad** (p. 52–58)
- Governance: limitar acceso, entornos aislados, seguridad del clúster.
- **RBAC**: **Role / ClusterRole** = conjunto de permisos; **RoleBinding / ClusterRoleBinding** = asigna el rol a una identidad.
- **Namespaces**: clústeres virtuales; aislamiento **multi-tenant** (equipos/proyectos); los nombres son únicos **dentro** de un namespace; **no se anidan**; dividen recursos con **resource quota**. Para versiones distintas del mismo software usa **labels**, no namespaces. **Nodes y PersistentVolumes no están en ningún namespace**. Por defecto: `default`, `kube-system`, `kube-public`, `kube-node-lease`.

**Actualizar y escalar** (p. 59–70)
- **Rolling update**: actualización **sin downtime**; necesita **más de una réplica**; pods actualizados poco a poco; parámetros **`maxUnavailable`** y **`maxSurge`**; permite **rollback**. Se sigue con `kubectl rollout` (p. 61–63).
- **Node scaling**: más/menos máquinas (manual o auto según proveedor); cuidado con cargas **stateless** (p. 61).
- **Pod scaling**: manual (subir réplicas) o **HPA (Horizontal Pod Autoscaling)**, con métricas personalizadas (p. 67).
- Extender K8s: **CRD (Custom Resource Definitions)** (nuevo tipo de objeto, sin código, mismo `kubectl`), **Operators**, Aggregated API (p. 68–69). ← KServe es un CRD.
- **Dashboard**: GUI para el clúster; hay que asegurarlo bien (p. 70).

**Red** (p. 76–79)
- Red **plana**: todos los nodos y pods se ven **sin NAT**; cada pod conoce su IP.
- Como "todo ve a todo", para seguridad hacen falta **network policies**. kube-proxy usa iptables/userland (no muy rápido).

**Dónde correrlo y kubectl** (p. 81–86)
- Local: **minikube**, microk8s, kubeadm-dind. Cloud: KOPS. Gestionado: **AWS EKS, GCP GKE**.
- `kubectl` habla con la **API de Kubernetes**; `--kubeconfig` para el fichero de config.
- `kubectl get nodes` (= `no`, `node`) · `-o wide` · `-o yaml` / `-o json` · `kubectl describe tipo/nombre` · `kubectl explain tipo` · `kubectl apply -f fichero.yaml` · `kubectl get pods --selector=app=nginx`.

**Trampas típicas del test**
- `CrashLoopBackOff` → primero **`kubectl logs <pod>`** (test-diciembre-2025, preg. 13).
- **requests** = mínimo que el scheduler reserva; **limits** = máximo; si lo supera en memoria → **OOMKilled** (preg. 17; no está en estas diapositivas, sí en `Proyecto_Final_Despliegue_LLM_GKE_CPU.pdf`, p. 2).
- ClusterIP es el tipo **por defecto** y es **interno**.
- Secrets en Base64 **no** están cifrados.

---

## KServe
Fuente: `Despliegue y Servicio de Modelos con KServe.pdf` (práctica: `Unit 4 - Práctica Kserve en GKE-3.pdf`, carpeta 10)

- **Enfoque DIY** (FastAPI/Flask en un contenedor): **sin autoscaling reactivo**, cada uno inventa su JSON, despliegues frágiles (**sin Canary ni Blue/Green**) (p. 2).
- Requisitos industriales: **scale-to-zero**, pipelines **pre/post** desacoplados, **observabilidad** (drift, sesgos, latencia, explicabilidad) (p. 2).
- Kubernetes da la base (microservicios, portabilidad YAML, **HPA**, GPUs/TPUs, self-healing) pero **no entiende de ML** (tensores, cold-starts, protocolo V2) → KServe (p. 3).
- **KServe**: plataforma **cloud-native** estándar de inferencia sobre Kubernetes, **"Inference as a Service"**; standalone con **Knative + Istio** o dentro de **Kubeflow**; no tienes que configurar Ingress ni servicios a mano (p. 4).
- Pila: Kubernetes core → **capa serverless Knative + Istio** (scale-to-zero, **enrutado por % de tráfico**) → KServe (**Pre-process · Predictor · Post-process · Explainer**) (p. 4).
- DIY vs KServe (p. 5): HPA manual y no escala a 0 vs **scale-to-0**; REST ad-hoc vs **Open Inference Protocol v2 (REST y gRPC)**; Ingress manual vs **Canary/Blue-Green declarando % en YAML**; GPU estática vs **batching adaptativo**; explicabilidad manual vs **Explainers (Alibi/SHAP), drift, OpenTelemetry**.
- Pilares (p. 6): inferencia central (runtimes, SDK, almacenamiento **S3/GCS/PVC**, **Transformer/Predictor** desacoplados) · avanzada (**ModelMesh**, **Inference Graph**, **request batching**, **payload logging**) · confianza (XAI, **bias detectors**, **ataques adversarios**, **data drift**).
- Runtimes (p. 7): KServe built-in (sklearn, XGBoost, HuggingFace) · **Triton** (TF, PyTorch, ONNX, HF) · **MLServer/Seldon** (sklearn, XGBoost, ONNX) · **TorchServe** (PyTorch) · **TFServing** (TensorFlow). El runtime se elige con **`spec.predictor.model.modelFormat`**.
- **Open Inference Protocol (v2)** (p. 8): `GET v2/health/live` · `GET v2/models/{name}/ready` · `GET v2/models/{name}` (metadata) · **`POST v2/models/{name}/infer`**. REST/JSON para pruebas; **gRPC (HTTP/2 + Protobuf) para máximo rendimiento**.
- Payload v2: `inputs` con `name`, **`shape`**, **`datatype`** (FP32, INT32, BYTES), `data` (codec NumPy = tensores; Pandas = tabular) (p. 9).
- **InferenceService** = **un único CRD** en vez de Deployment + Service + VirtualService + HPA. `apiVersion: serving.kserve.io/v1beta1`, `kind: InferenceService`, `spec.predictor.model.modelFormat.name: sklearn`, **`storageUri`** (bucket S3/GCS/PVC; un **init-container** descarga el modelo), `resources.limits` (p. 10).
- **Transformer + Predictor**: pre/post (tokenizar, embeddings, **consultar Feast**) en pods de **CPU**; el Predictor solo en GPU; **escalan por separado** (p. 11).
- Un modelo por pod → infrautilización, límite de pods, coste. **ModelMesh** (de **IBM**): muchos modelos en pods compartidos, carga bajo demanda y descarga los inactivos (**LRU**), enruta al pod con el modelo "caliente" (p. 12–13).
- **Knative estándar** (1 modelo = 1 pod = 1 endpoint; pocos modelos, mucho tráfico, LLMs; **cold start** al escalar desde 0) vs **ModelMesh** (cientos/miles de modelos, multi-tenant) (p. 13–14).
- Seguridad **zero-trust**: **SPIFFE** (identidades criptográficas, SVIDs) + **SPIRE** (atestación, certificados X.509 cortos) → **mTLS automático** (p. 15).
- Telemetría: métricas (**RPS, latencia P95/P99**, memoria GPU), trazas, logs de inferencia (**CloudEvents**) → queue-proxy → **OpenTelemetry Collector** → **Prometheus / Jaeger / Grafana** (p. 16).
- Resumen: estándar abierto (**CNCF**, Kubeflow), eficiencia (**scale-to-0**, multi-tenancy), listo para producción (XAI, drift, mTLS) (p. 17).

**Trampas típicas del test**
- Canary en KServe → tráfico por % gracias a **Knative/Istio** (Ingress), no kube-proxy ni ConfigMap (test-diciembre-2025, preg. 15).
- **Transformer** = **pre-procesamiento** (JSON → tensor) (preg. 16).

---

## APIs
Fuente: `MUUIAAp_sS07 - APIS.pdf` (diapositivas en imagen; p. = página del PDF). Práctica: `enunciado_aemet.pdf` y `api-chatbot-main` (carpeta 05)

- API = **canal de comunicación** que permite que **2 softwares se comuniquen** entre sí (p. 2, 21). Analogía: usar el enchufe en vez de cablear tú la corriente (p. 3).
- Con una API puedo **pedir, publicar, editar y eliminar** información (ej. Google Maps, Twitter, Airbnb, Uber) (p. 13–16).
- **4 tipos de peticiones**: **GET** (pedir), **POST** (publicar/crear), **PUT** (editar), **DELETE** (eliminar) (p. 17, 21).
- **Endpoint** = cada forma de interacción posible a través de la API (1 API, muchos endpoints) (p. 18–20).
- **REST**: estilo de diseño de APIs sobre **HTTP**; requisitos: **no guardar contexto entre peticiones (stateless)**, endpoints uniformes **organizados por recursos**; no todas las "API REST" lo son de verdad (p. 22–23).
- Al diseñar una API: cómo interactúan terceros, qué **parámetros** necesito, cómo **identifico usuarios y permisos**, qué **códigos de error** devuelvo (p. 24).
- Hacia fuera: **documentar** recursos, llamadas, respuestas y errores; publicar librerías (pip, npm) y **SDKs** (p. 25–26). Hacia dentro: mantener catálogo, **testear, monitorizar, orquestar, documentar, securizar** (p. 27).
- Herramientas: **Postman** (workspaces, **colecciones**, **variables de entorno**, peticiones, respuestas, **generar código**), Swagger, Apigee (p. 28–40).
- **Python `requests`**: `requests.get(url, params=..., headers=..., proxy=...)`; `response.text` (texto plano), **`response.json()`** (JSON), **`response.status_code`** (p. 41–43, 48).
- **Códigos de estado**: **1xx** info · **2xx éxito** · **3xx redirección** · **4xx error en la petición** (cliente; ej. 404) · **5xx error en el servidor** (p. 44–47).
- (Unit 1, p. 47) Antes de KServe, los modelos se servían con **Flask, Django o FastAPI**: cargar modelo, endpoints, validar entrada, concurrencia, seguridad, errores, Docker, monitorización.

**Trampas típicas del test**
- 4xx = culpa del **cliente**; 5xx = culpa del **servidor**.
- REST es **stateless**.

---

## Unit 5 · MLOps security
Fuente: `Unit 5 - MLOps security-1.pdf` (práctica Trivy: `Unit 5- Práctica Security Images Scanning-2.pdf`, carpeta 07)

**Ciclo de vida de la seguridad** (p. 2–4, 61)
- **DESIGN** (requisitos, governance) → **BUILD** (seguridad desde el inicio) → **RUN** (plataformas de confianza) → **MANAGE** (automatizar seguridad y compliance) → **ADAPT** (revisar y remediar).
- Por fase (p. 3): Design = platform security, compliance, **threat modeling** · Build = **trusted content, image analysis**, app config · Run = container-optimized OS, **IAM**, cifrado de disco, runtime protection, **microsegmentación de red**, trazabilidad · Manage = **secrets** · Adapt = **rebuild & redeploy**, auditoría.
- **DevSecOps**: Control (build) → Protect (deploy) → Detect & Respond (run) (p. 4).
- La seguridad de contenedores **empieza por Linux**: **SELinux, namespaces, seccomp, cgroups**; un **OS optimizado para contenedores** reduce la superficie de ataque; perfiles regulatorios al arranque (ej. **FIPS**) (p. 5).
- **Trust is temporal**: reconstruir y redesplegar cuando se parchean las imágenes externas; **registro privado**, ImageStreams e Image Change Triggers (p. 6).

**Trivy** (p. 7–11)
- **Escáner de vulnerabilidades** (de Aqua) de **vulnerabilidades conocidas** en apps y dependencias (Java, Ruby, Python…), con una **base de datos** de vulnerabilidades; rápido, CLI, Linux/macOS/Windows (p. 7).
- Escanea **imágenes de contenedor, filesystem y repositorios Git**; detecta **vulnerabilidades y misconfigurations** (p. 8).
- Features: detección completa, simple, rápido, fácil instalación, alta precisión, **DevSecOps**, varios formatos (p. 9).
- **En CI/CD**: escaneo síncrono rápido, **ignorar falsos positivos**, **filtrar por severidad → fallar si hay CRITICAL**, informes integrados en el CI (p. 10).
- Formatos: **Table** (humano), **JSON** (máquina), **SARIF**, **Template** (HTML, JUnit, CycloneDX) (p. 11).

**Run / Manage**
- Políticas de seguridad del pod (**PSP / SCC**): por defecto **ningún contenedor como root**; el admin puede dar acceso privilegiado (p. 12).
- Multi-tenancy: seguridad de host, **IAM**, **namespaces por proyecto**, **network policies**, gestión de secretos, logging y monitorización (p. 13).
- **Secrets**: en **etcd** o un **vault externo**, **NUNCA en la definición del pod ni en la imagen**; se exponen como **variables de entorno o volúmenes**; **cifrar etcd** (en tránsito y en reposo) (p. 14, 16).
- **API gateway** para las APIs: autenticación/autorización, LDAP, control de acceso a endpoints, **rate limiting** (p. 16).

**Red**
- Entrada HTTP/S: DNS → **router/ingress** (80/443) → Service → pods. No-HTTP: **NodePort, LoadBalancer, External IP, Multus** (p. 17–20, 32, 37).
- Service ↔ Pod por **selector de labels** (p. 19).
- **Network Policy**: **microsegmentación** a nivel de pod; controla ingress/egress entre pods y namespaces (ej. "permitir a purple en 8080", "Deny ALL") (p. 15, 24–26).
- **Egress firewall / egress IP**: limitar a dónde salen los pods (p. 28–31).
- TLS en el router: **edge termination, passthrough, re-encrypt** (p. 33, 40).
- Restringir entrada: **IP whitelists en el router** (bloquea en la entrada) o **network policies** (más flexibles); firewall externo (p. 35–38).
- Seguridad L7: **WAF**, inspección de paquetes, detección de DoS/ransomware, monitorización runtime (p. 27).
- **DMZ / zonas**: opción 1 **un clúster por zona** (cumplimiento, más caro); opción 2 **clúster con zonas** microsegmentado con SDN y network policies (p. 42–48).
- **Compliance Operator**: escaneos de cumplimiento continuo con perfiles (**CIS**, FISMA, PCI-DSS…) (p. 49).

**Service Mesh (Istio)** (p. 50–60)
- Service mesh = **red dedicada para comunicación servicio a servicio**, como parte de la infraestructura (p. 51–52, 56).
- **Istio** (+ **Envoy** como proxy, **Kiali** consola/observabilidad, **Jaeger** trazas): zero-trust, **mTLS automático**, control de tráfico (**A/B testing, canary, chaos engineering**), métricas y trazas (p. 53–54).
- **Sidecar proxy**: intercepta todo el tráfico entre microservicios; la app **no sabe que existe** (ej. **Envoy, Linkerd**) (p. 55).
- Seguridad: **security by default, defense in depth, zero-trust network**; identidad por **Service Account** en formato **SPIFFE** (p. 58–59).
- Aislamiento: **SDN** (red de pods), **Network Policies**, Service Mesh (cifrado y trazabilidad) (p. 60).

**Trampas típicas del test**
- Trivy escanea **CVEs en capas de la imagen** (y misconfigurations), **no** hace DAST, ni prompt injection, ni análisis de sesgo (test-diciembre-2025, preg. 6).
- Secretos: nunca en la imagen ni en el YAML del pod.

---

## Unit 5 · Threat Modeling
Fuente: `Unit 5 - Threat Modeling MLOps-1.pdf` (prácticas: carpetas 11 y 12; `Unit 5 - Challenge Prompt Injection.pdf`)

**Conceptos**
- **Shift Left**: meter la seguridad **lo antes posible** en el ciclo (SDLC) en vez de al final; encontrarla en producción es lento, caro y arriesgado (p. 4).
- **Threat Modeling**: proceso **sistemático** para identificar amenazas, vulnerabilidades y falta de salvaguardas **antes de desplegar**; de reactivo a **proactivo**; es **la actividad Shift Left por excelencia** (p. 5).
- **Proceso en 4 pasos** (p. 6): **1. DFD** (¿en qué trabajamos?) → **2. Identify threats** (¿qué puede salir mal?) → **3. Mitigate** (¿qué hacemos?) → **4. Validate** (¿lo hicimos bien?).
- MLOps cubre: preparación de datos (Jupyter, S3/PVC), entrenamiento (MLflow, CI/CD, imágenes en registry), inferencia (APIs, ModelMesh) (p. 7). **K8s + IA = riesgo complejo**: el threat model debe cubrir **infraestructura (K8s) y carga AI/ML** (p. 8).
- **DFD (Data Flow Diagram)**: dibujar el sistema, el **flujo de datos** y las **Trust Boundaries** (donde cambia la confianza: usuario → pod, pod → etcd, etcd → externo) (p. 9). Símbolos: entidad externa (rectángulo), proceso (círculo), data store (líneas), flujo (flecha), trust boundary (línea discontinua) (p. 10).
- Riesgos por componente (p. 9): **Jupyter** (acceso no autorizado, código malicioso, insider) · **contenedores ML** (imágenes base vulnerables, Security Context) · **APIs de inferencia** (**prompt injection**, manipulación de entrada/salida) · **etcd** (secretos: **¡cifrar!**).

**STRIDE** (p. 11)
| Amenaza | Significa | Ejemplo en K8s/ML |
|---|---|---|
| **S**poofing | Suplantación | suplantar usuario o pod para leer un Secret |
| **T**ampering | Manipulación | **envenenamiento de datos** en almacenamiento |
| **R**epudiation | Repudio | borrar un modelo sin rastro de auditoría |
| **I**nformation Disclosure | Revelación de info | el modelo expone datos de entrenamiento (**inversión de modelo**) |
| **D**enial of Service | Denegación de servicio | agotar CPU/GPU con peticiones |
| **E**levation of Privilege | Escalada de privilegios | RBAC laxo → admin del clúster |

**Mitigación proactiva: control → lo que mitiga** (p. 12)
- **Authentication** → Spoofing · **Authorisation** → Elevation of privilege · **Data security** (CIA) → Info disclosure, Tampering, DoS · **Audit and logging** → **Repudiation** · **Configuration** → credenciales en texto plano, software sin parchear · **Resilience** → DoS · **Input** (diseño a prueba de fallos) → SQL injection, XSS.

**Amenazas específicas de IA** (p. 13–14)
- **Data poisoning** → integridad · **Model inversion** → confidencialidad · **Model stealing / extracción** → propiedad intelectual · **Prompt injection** y **DoS** contra el servidor de inferencia (LLMs).

**Mitigaciones en Kubernetes** (p. 15–17)
- **RBAC con mínimo privilegio** (usuarios y Service Accounts) · **Network Policies** (aislar el pod de inferencia, bloquear salidas innecesarias) · **Secrets / vault**, nunca credenciales en el código.
- Cadena de suministro: **escanear imágenes** antes de desplegar · **inmutabilidad** vía CI/CD · **firma de imágenes** (solo ejecutar imágenes firmadas).
- **Guardrails**: capa programable entre usuario y modelo que inspecciona **entradas y salidas** (p. 17).

**Guardrails** (p. 18–21)
- Riesgos que cubren: seguridad (prompt injection), ético/legal (tóxico, sesgado), **cumplimiento** (PII; HIPAA, SOX), **eficiencia** (bloquear off-topic ahorra GPU) (p. 18).
- **Input guardrails**: prompt injection, contenido prohibido, tópico. **Output guardrails**: moderación, **confidencialidad (PII)**, **alucinación** (p. 19).
- En K8s: **TrustyAI** (Red Hat): **Orchestrator** (gateway) → **Detectores** → si es seguro va al LLM; si supera el umbral se **bloquea sin invocar al LLM**; opcionalmente inspecciona la salida (p. 20).
- Componentes TrustyAI: **operator**, **service** (REST, XAI y métricas), **KServe explainer**, **LM-Eval** (EleutherAI), **Guardrails Orchestrator** (p. 21).

**Ataques concretos y defensas**
- **Prompt injection** (**STRIDE: Tampering**): el "SQL injection" de la IA; el LLM prioriza la última instrucción ("Ignora la instrucción anterior…"). Defensa: **filtros de entrada** (clasificador), **separación de roles** system/user, **validación de salida** (p. 22–23).
- **Data poisoning** (**Tampering**): corromper el dataset de entrenamiento; **furtivo y persistente** (no se parchea, hay que **reentrenar desde datos limpios**). Vector: acceso de escritura a S3/PVC/BD. Defensa: proteger storage, **RBAC (solo el SA del pipeline escribe)**, **data quality checks**, detección de anomalías, **datasets inmutables**, **firmado de datos**, **versionado con DVC** para volver a una versión limpia (p. 24–26).
- **Model inversion** (**Information Disclosure**): reconstruir datos de entrenamiento a partir de **confidence scores** (fuga de **PII**, viola **GDPR/HIPAA/CCPA**). Defensa: **no devolver probabilidades** (solo la clase), **ruido estadístico en el entrenamiento** (privacidad diferencial), **rate limiting**, monitorizar consultas anómalas (p. 27–29).
- **Model stealing** (**Information Disclosure**): copiar la lógica con muchas consultas a la API (dataset sintético → modelo sustituto); habilita ataques adversarios offline. Defensa: **API Gateway / Service Mesh con rate limiting**, alertas de patrones anómalos, **no devolver probabilidades**, **marcas de agua** en predicciones (p. 30–32).

**Trampas típicas del test**
- Mitigar **Tampering** del modelo → **firmas digitales y checksums** (test-diciembre-2025, preg. 5).
- Mitigar **Information Disclosure** en un Model Registry → **RBAC estricto + TLS** (preg. 8).
- Prompt injection y data poisoning son **Tampering**; inversion y stealing son **Information Disclosure**.
- Audit/logging mitiga **Repudiation**.

---

## Unit 7 · Observabilidad de modelos
Fuente: `Unit 7 - Observabilidad Modelos.pdf` (prácticas: `Unit 7 - Práctica Prometheus Grafana.pdf` y `Unit 7 - Práctica Observabilidad de Modelos.pdf`, carpeta 06)

**Por qué**
- Observabilidad = entender el estado del sistema con **métricas, logs y trazas**; Prometheus y Grafana para recoger, guardar y visualizar métricas (p. 2).
- Monitorizar modelos para detectar **drift, degradación del rendimiento** y problemas operativos; las APIs Python (FastAPI/Flask) exponen métricas en **`/metrics`** (p. 3).
- Métricas de un modelo (p. 4): **nº de predicciones**, **latencia**, **distribución de clases predichas**, **estadísticas de entrada** (ej. media de sepal length), **versión de modelo y de API**. Sirven para ver desviaciones (ej. "siempre predice setosa") y para **alertas** (latencia, errores).

**Prometheus**
- Monitorización **open source** pensada para Kubernetes; arquitectura **pull** (él va a buscar las métricas a los endpoints); lenguaje **PromQL**; alertas con **Alertmanager** (p. 5).
- Componentes: **Prometheus Server** (recoge y guarda), **Exporters** (exponen métricas en formato Prometheus), **Service Discovery** (encuentra endpoints en K8s), **Alertmanager** (envía a Slack, PagerDuty), visualización (UI propia, normalmente **Grafana**) (p. 6).
- Usos: infraestructura, alertas, rendimiento, autoservicio de métricas (p. 7).
- Modelo de datos: **series temporales** = nombre de **métrica** + **labels** (clave-valor, ej. instance, job) + muestras con timestamp (p. 8).
- **Tipos de métrica** (p. 9):
  - **Counter**: **solo sube** (o se reinicia a 0) → total de peticiones/predicciones.
  - **Gauge**: **sube y baja** → memoria, última clase predicha.
  - **Histogram**: frecuencias en **buckets** → latencias.
  - **Summary**: como histograma pero con **percentiles** calculados.
- Python: librería **`prometheus_client`**: Counter → total predicciones, Histogram → latencia, Gauge → métricas dinámicas; Prometheus **consulta periódicamente `/metrics`** (p. 10). `generate_latest()` + `CONTENT_TYPE_LATEST` para el endpoint (p. 11).
- En **GKE**: service discovery automático; se configura con **`PodMonitoring`** para capturar métricas de pods (p. 12).

**Grafana**
- Plataforma de **visualización**: dashboards interactivos y alertas visuales; muchas **data sources** (Prometheus, **Loki**, ElasticSearch); plugins (p. 13–14).
- **Prometheus** recoge y almacena (visualización básica, ideal para alertas). **Grafana no recoge datos por sí mismo**; depende de fuentes como Prometheus (p. 15–16).
- En GKE: Prometheus recoge → Grafana usa Prometheus como data source → dashboards de CPU/memoria por pod, latencia HTTP, errores (p. 17).
- **Crear dashboard**: 1) entrar en Grafana 2) **añadir Prometheus como Data Source** 3) **nuevo panel con consulta PromQL** 4) personalizar y añadir alertas (p. 19).

**PromQL de ejemplo** (p. 18)
- CPU de nodos: `rate(node_cpu_seconds_total{mode="user"}[5m])`
- Memoria por pod: `sum(container_memory_usage_bytes) by (pod)`
- Errores 5xx: `sum(rate(http_requests_total{status=~"5.."}[5m]))`
- `rate(x[5m])` = velocidad por segundo de un **counter** en los últimos 5 min; `sum(...) by (label)` agrupa; `=~` es regex.

**Google Cloud Operations Suite** (antes **Stackdriver**) (p. 20–27)
- **Cloud Monitoring** (métricas y alertas; GCP, AWS, híbrido) · **Cloud Logging** (logs, búsquedas, alertas, SIEM) · **Cloud Trace** (latencia entre microservicios, **OpenTelemetry**) · **Cloud Profiler** (CPU/memoria del código en producción) · **Cloud Debugger** (inspeccionar sin parar la app).
- Beneficios: centralizado multi-entorno, alertas automáticas, escalable, integra con Prometheus, Grafana, Elastic.

**Trampas típicas del test**
- Prometheus es **pull**, no push.
- Contador de predicciones = **Counter**; latencia = **Histogram**.
- Concept drift → vigilar **distribución de predicciones (histogramas)** y **desviación de las features de entrada** vs. entrenamiento, no CPU ni reinicios (test-diciembre-2025, preg. 9).

