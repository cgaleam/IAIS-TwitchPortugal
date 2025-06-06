# Twitch Social Network - Portugal

Este dataset representa la red social de usuarios de Twitch que transmiten en portugués, recopilada en mayo de 2018. Cada nodo representa un usuario de Twitch, y cada arista representa una amistad mutua entre streamers.

## 📊 Dataset

Este dataset incluye datos tabulares de canales de Twitch que transmiten en **portugués**, con información relevante para predecir si un usuario es **partner** o no. Cada fila representa un canal, y las columnas contienen atributos numéricos y categóricos extraídos de su historial.

### Atributos:

- `id`: Identificador único del canal (cadena de Twitch).
- `days`: Número de días que el canal ha estado activo (vida útil).
- `mature`: Indica si el canal está marcado como contenido para adultos (`True` = sí, `False` = no).
- `views`: Total de visualizaciones acumuladas del canal.
- `partner`: Etiqueta objetivo binaria que indica si el canal es partner de Twitch (`True` = sí, `False` = no).
- `new_id`: Identificador numérico asignado para representar el canal en la red (mapeo interno para modelos de grafos).

### Detalles:

- **Formato:** `.csv`  
- **Tamaño:** 1,912 filas (canales), 6 columnas (atributos)  
- **Fuente:** Datos extraídos de la red social de Twitch Portugal (mayo de 2018)  
- **Tarea supervisada:** Clasificación binaria (`partner`)

## 🎯 Objetivos

- Analizar la estructura de la red social de los delfines.
- Generar distintos modelos y evaluar su rendimiento sobre un conjunto de evaluación.
- Familiarizarse con los conceptos básicos de la teoría de grafos 
- Familiarizarse con las librerías “NetworkX” y “Scikit-Learn” de Python. 
- Seleccionar el modelo que realice una mejor clasificación.

## ⚙️ Herramientas y tecnologías

- **Python** (NetworkX, Pandas, Scikit-learn)

## 🔍 Metodología

Posteriormente se expondrá como se ha trabajado.

## 🤝 Créditos

Dataset escogido de la plataforma https://github.com/benedekrozemberczki/datasets

