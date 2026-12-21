# 02 · Git y DVC

**PDF:** `Unit 2- Desarrollo y versionado de modelos.pdf` (pág. 3-7)
**Qué hace:** git versiona el código; DVC versiona los datos. En git solo va una "ficha" `.dvc` con el md5 del dato; el dato va a la caché de DVC y al remoto (DagsHub).

## Archivos
- `.dvc/config`: configuración de DVC y URL del remoto (va a git)
- `.dvc/config.local`: usuario y token de DagsHub (NO va a git)
- `data/iris_dataset.csv.dvc`: ficha del dato (md5 + tamaño) → va a git
- `data/.gitignore`: hace que git ignore el CSV real

## Comandos en orden
```bash
python -m venv .venv && source .venv/Scripts/activate
pip install -r requirements.txt
dvc init                                   # crea .dvc/ y .dvcignore
git rm --cached data/iris_dataset.csv      # si git ya seguía el CSV
git commit -m "Configure DVC for data versioning"

dvc add data/iris_dataset.csv              # versión 1: caché + ficha .dvc
git add data/.gitignore data/iris_dataset.csv.dvc
git commit -m "Add initial version of the iris dataset"

echo "3, 5.8, 4.0" >> data/iris_dataset.csv
dvc status                                 # "modified": el dato no coincide con la ficha
dvc add data/iris_dataset.csv              # versión 2: nuevo md5
git add data/iris_dataset.csv.dvc
git commit -m "Update iris dataset to version 2"

# Remoto en DagsHub (repo conectado desde dagshub.com > Create > Connect a repository > GitHub)
dvc remote add origin https://dagshub.com/USUARIO/REPO.dvc
dvc remote default origin
dvc remote modify origin --local auth basic
dvc remote modify origin --local user USUARIO
dvc remote modify origin --local password TOKEN
dvc push                                   # sube los datos
git add .dvc/config && git commit -m "Add DagsHub DVC remote" && git push
```
Descargar los datos en otro sitio: `git clone ...` + `dvc pull`.

## Qué cambiar si me piden…
- Otro dataset: `dvc add ruta/al/archivo` y hacer commit de su `.dvc` y su `.gitignore`.
- Otro remoto: cambiar la URL en `dvc remote add` (o `dvc remote modify origin url NUEVA_URL`).

## Errores típicos
- `cannot import name '_DIR_MARK'` → `pip install "pathspec<1"`
- `'Repo' object has no attribute 'stage'` → `pip install "dulwich<0.23"`
- `'.dvc' exists` tras un `dvc init` fallido → `dvc init -f`
- `dvc: command not found` → no está activo el `.venv` (`source .venv/Scripts/activate`)