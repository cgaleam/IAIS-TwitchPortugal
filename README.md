# 🎮 Twitch Gamers Dataset

Este dataset contiene información sobre usuarios de Twitch, incluyendo métricas de actividad, afiliación, idioma, y más. Es ideal para análisis de comportamiento de usuarios, predicción de afiliaciones, clasificación de cuentas activas/inactivas y modelos de crecimiento de visualizaciones.

## 📊 Dataset

El dataset incluye datos tabulares de múltiples canales con los siguientes atributos:

- `views`: Total de visualizaciones del canal.
- `mature`: Si el canal está marcado como contenido para adultos (1 = sí, 0 = no).
- `life_time`: Días de vida del canal (diferencia entre `created_at` y `updated_at`).
- `created_at`: Fecha de creación del canal.
- `updated_at`: Última fecha de actividad registrada.
- `numeric_id`: Identificador numérico del canal.
- `dead_account`: Indicador de si la cuenta está inactiva (1 = sí, 0 = no).
- `language`: Idioma principal del canal (por ejemplo, EN, FR, JA).
- `affiliate`: Si el canal es afiliado (1 = sí, 0 = no).

Formato original: `.csv`  
Fuente: Datos simulados para fines académicos y de análisis.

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

