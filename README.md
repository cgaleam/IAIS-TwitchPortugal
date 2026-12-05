# Aprendizaje automático relacional aplicado a Twitch Portugal
 
### Resumen
 
El objetivo es predecir si un canal de Twitch es **partner** de la plataforma a partir de su posición en la red social. Se construye un grafo con las relaciones entre canales, se extraen métricas estructurales (centralidad, agrupamiento y comunidades) y se combinan con los atributos originales para entrenar y comparar tres modelos: **Naive Bayes, árbol de decisión y k-NN**.
 
Además, se hace un **estudio de ablación**: se reentrenan los modelos eliminando cada grupo de métricas para ver qué información estructural aporta valor a cada uno.
 
> Proyecto académico realizado en la Universidad de Sevilla asgnatura de IA, en pareja con Francisco Javier Martos Romero.

### Dataset
 
- **Fuente:** Twitch Portugal (`musae_PTBR`), de la colección [benedekrozemberczki/datasets](https://github.com/benedekrozemberczki/datasets).
- **Tamaño:** 1.912 canales.
- **Archivos usados:**
  - `musae_PTBR_edges.csv`: aristas del grafo (`from`, `to`).
  - `musae_PTBR_target.csv`: atributos de cada canal.
- **No utilizado:** `musae_PTBR_features.json`, con características anonimizadas que no se emplearon en este trabajo.
 
| Atributo | Descripción |
|---|---|
| `id` | Identificador único del canal |
| `days` | Días que el canal lleva activo |
| `mature` | Si el canal está marcado como contenido para adultos |
| `views` | Visualizaciones acumuladas |
| `partner` | **Variable objetivo**: si el canal es partner de Twitch |
| `new_id` | Identificador numérico interno para el grafo |

### Métricas relacionales extraídas
 
Se construye un grafo dirigido a partir de las aristas y se calculan con NetworkX las siguientes métricas por nodo:
 
| Grupo | Métricas |
|---|---|
| **Centralidad** | Degree, betweenness, closeness |
| **Agrupamiento** | Clustering coefficient, square clustering, triangle clustering |
| **Comunidades** | Louvain, Label Propagation |
 
Tras unir las métricas con los atributos originales se limpian y transforman los datos (codificación de las comunidades, normalización de columnas como `triangle_clustering`) y se generan **cuatro versiones del dataset**: todos los atributos, sin centralidad, sin agrupamiento y sin comunidades.

### Metodología
 
1. **Cálculo de métricas** (`metricas.ipynb`): carga de nodos y aristas, construcción del grafo y exportación de las métricas a CSV.
2. **Construcción del dataset** (`crear_dataset.ipynb`): unión de métricas y atributos, limpieza y generación de las cuatro variantes.
3. **Entrenamiento y evaluación** de los tres modelos con ajuste de hiperparámetros.
 
| Modelo | Preparación y ajuste |
|---|---|
| **Naive Bayes** (`CategoricalNB`) | Discretización con `KBinsDiscretizer` (7 intervalos, codificación ordinal, estrategia por cuantiles). `alpha` ajustado con `GridSearchCV` (validación cruzada estratificada de 10 particiones, métrica recall). Partición 80 % / 20 %. |
| **Árbol de decisión** | Búsqueda en rejilla de `max_depth` (3, 5, 10) y `min_samples_split` (3, 5, 10). Validación por retención 80 % / 20 %. Mejor configuración: profundidad 5, `min_samples_split` 5. |
| **k-NN** | Normalización con `MinMaxScaler`. Búsqueda en rejilla de `n_neighbors` (1, 3, 5) y distancia (euclídea, Manhattan). Validación por retención 80 % / 20 %. Mejor configuración: k = 1, distancia euclídea. |

### Estructura del repositorio
 
```text
.
├── data/       # Datos originales del dataset
├── metrics/    # Métricas de grafo calculadas (CSV)
├── tables/     # Tablas unificadas y variantes del dataset
├── models/     # Entrenamiento y evaluación de los modelos
├── src/        # Cuadernos y código fuente
├── doc/        # Memoria del trabajo e imágenes
└── README.md
