# 01 · Linux

**PDF:** `Práctica Repaso Linux.pdf`
**Qué hace:** repaso de la terminal, el editor `vi` y las variables de entorno.

## Ejercicio 1: vi (pág. 9-10)
```bash
cd 01-linux/practica_vi
vi mlops_config.yaml
```
Dentro de vi: `i` para escribir · `Esc` vuelve al modo comando · `dd` borra una línea · `yy` copia · `p` pega · `x` borra un carácter · `o` abre una línea nueva · `u` deshace · `:g/v1/s//v2/g` reemplaza · `:wq` guarda y sale · `:q!` sale sin guardar.

## Ejercicio 2: variables de entorno (pág. 13-15)
```bash
cd 01-linux/practica_env
python pipeline.py                # Error: variable no encontrada
export MODELO_VERSION="v1.0.1"    # crea la variable para esta sesión
echo $MODELO_VERSION              # muestra su valor
python pipeline.py                # Iniciando pipeline para la versión: v1.0.1
unset MODELO_VERSION              # la borra
python pipeline.py                # Error otra vez
```
Para que sea permanente: añadir el `export` al final de `~/.bashrc` y ejecutar `source ~/.bashrc`.

## Si me piden otra variable
Cambiar el nombre en `export NOMBRE=...` y en `os.environ.get("NOMBRE")` dentro de `pipeline.py`.

## Errores típicos
- En Git Bash, al pegar se cuelan `^[[200~` o `~` → escribe el comando a mano.
- `python3` no existe en Windows → usa `python`.
- `VAR = valor` con espacios → error. Va sin espacios: `VAR=valor`.