"""
Recomendador de películas usando matrices.

La tabla de calificaciones R se aproxima multiplicando dos tablas pequeñas:
    R  ≈  P · Qᵀ
P = gustos de cada persona      Q = características de cada película
"""

import numpy as np

personas = ["Ana", "Luis", "Marta", "Pedro", "Sofía",
            "Carlos", "Elena", "Jorge", "Lucía", "Diego"]
peliculas = ["Matrix", "Interestelar", "Avengers", "Mad Max", "Inception",
             "Titanic", "Coco", "La La Land", "Toy Story", "Diario de una pasión"]

# 1. Matriz de calificaciones (filas = personas, columnas = películas, 0 = no la vio)
R = np.array([
    [5, 5, 4, 0, 5, 2, 0, 2, 3, 1],
    [5, 4, 5, 5, 0, 1, 3, 0, 3, 0],
    [1, 2, 0, 1, 2, 5, 4, 5, 0, 5],
    [2, 0, 2, 1, 0, 4, 5, 4, 4, 5],
    [4, 5, 0, 3, 5, 0, 4, 3, 0, 2],
    [0, 4, 5, 5, 4, 2, 0, 1, 3, 1],
    [2, 3, 2, 0, 3, 4, 5, 0, 5, 4],
    [4, 0, 5, 4, 4, 0, 3, 2, 4, 0],
    [1, 0, 1, 2, 0, 5, 0, 5, 3, 4],
    [5, 5, 4, 4, 5, 1, 3, 0, 0, 2],
])

# 2. Máscara: 1 donde hay calificación, 0 donde no
M = (R > 0)

# 3. Dos matrices pequeñas con números al azar
azar = np.random.default_rng(42)
P = azar.random((10, 2))      # 10 personas  x 2 gustos
Q = azar.random((10, 2))      # 10 películas x 2 características

# 4. Aprender: medir el error y corregir, muchas veces
for vuelta in range(1, 2001):
    E = M * (R - P @ Q.T)             # error solo donde hay datos
    P_nueva = P + 0.01 * (E @ Q)      # corregir los gustos
    Q = Q + 0.01 * (E.T @ P)          # corregir las películas
    P = P_nueva

    if vuelta == 1 or vuelta % 500 == 0:
        error = np.sqrt((E ** 2).sum() / M.sum())
        print(f"Vuelta {vuelta:4}: error = {error:.3f}")

# 5. Matriz completa: ya no tiene huecos
estimadas = np.clip(P @ Q.T, 1, 5)

# 6. Recomendar a cada persona la mejor película que no ha visto
print("\nRecomendaciones:")
for i, nombre in enumerate(personas):
    no_vistas = np.where(M[i], 0, estimadas[i])   # las ya vistas quedan en 0
    mejor = no_vistas.argmax()
    if no_vistas[mejor] >= 3:
        print(f"  {nombre:7} -> {peliculas[mejor]} ({no_vistas[mejor]:.1f})")
    else:
        print(f"  {nombre:7} -> sin sugerencias por ahora")
