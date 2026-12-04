# Sistema de recomendación con factorización de matrices

Aplicación de las operaciones matriciales en Inteligencia Artificial. Asignatura: Álgebra Lineal.

El programa toma una matriz de calificaciones (10 personas × 10 películas) con casillas vacías, aprende dos matrices pequeñas **P** y **Q**, estima lo que falta y recomienda películas.

## Cómo ejecutarlo

Se necesita Python 3.10 o superior.

```
pip install -r requirements.txt
python recomendador.py
```

## Modelo

```
R_estimada = P · Qᵀ
```

| Matriz | Tamaño | Significado |
|---|---|---|
| R | 10 × 10 | Calificaciones (con huecos) |
| M | 10 × 10 | Máscara: 1 si hay calificación |
| P | 10 × 2 | Gustos de cada usuario |
| Q | 10 × 2 | Características de cada película |

## Operaciones matriciales usadas

- Producto de matrices (`P @ Q.T`, `E @ Q`, `E.T @ P`)
- Transpuesta
- Suma y resta de matrices
- Producto elemento a elemento con la máscara (`M * ...`)
- Producto de un escalar por una matriz
- Producto punto (dentro de cada multiplicación de matrices)

## Archivos

- `recomendador.py`: el programa, con datos de ejemplo inventados

## Limitaciones

Los datos son pequeños e inventados. El programa sirve para explicar el método, no para usarse en un servicio real.
