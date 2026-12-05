# TIENDA ONLINE
Proyecto de practicas para aprender Gitflow.

## Pasos de la practica

1. Creo el catalogo en `feature/productos` y lo uno a `develop`.
2. Preparo `release/1.0.0`, la uno a `main` y marco `v1.0.0`.
3. Empiezo `feature/carrito` desde `develop`.
4. Corrijo el nombre Ratón en `hotfix/1.0.1`, desde `main`.
5. Llevo la correccion a `main` y `develop`, con la etiqueta `v1.0.1`.
6. Uno el carrito a `develop` y preparo `release/1.1.0`.
7. Llevo la release a `main` y `develop` y marco `v1.1.0`.

Uso `git merge --no-ff` para que cada fusion se vea en el historial.
Conservo las ramas para poder compararlas mientras estudio.

## Ver el historial y ejecutar

Esta carpeta contiene una copia de la versión **1.1.0**. El recorrido original de las ramas y etiquetas está en [HISTORIAL.md](HISTORIAL.md). Las ramas de esta práctica no se han mezclado con las del repositorio del curso.

Desde la raíz del repositorio del curso:

```bash
cd Practicas_Git/Tienda_Gitflow
python3 src/carrito.py
```

El resultado muestra cómo se añade un ordenador y un teclado al carrito, se retira el teclado y queda un producto. Solo necesita Python; no requiere paquetes adicionales.

El repositorio local original conserva sus 14 commits, siete ramas y tres etiquetas. Allí se puede ejecutar `git log --oneline --graph --all --decorate` para estudiar las fusiones. También se ha guardado un respaldo completo antes de incorporar la práctica.
