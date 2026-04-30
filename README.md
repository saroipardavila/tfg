# Sistema de Recomendación Personalizado

Código fuente del Trabajo Fin de Grado de Saroi Pardavila Herrero, perteneciente
al Grado en Ciencia de Datos de UNIR.

Este proyecto implementa un sistema de recomendación personalizado para un 
marketplace de ecommerce orientado al alquiler de productos, basado en el 
análisis del comportamiento de los usuarios y técnicas de Ciencia de Datos y 
aprendizaje automático.

## 🚀 Descripción del proyecto

El objetivo del sistema es generar recomendaciones personalizadas de productos 
en función de las interacciones de los usuarios dentro de la plataforma 
(visualizaciones, clics, favoritos y compras).

Para ello, se ha desarrollado un sistema híbrido que combina:

* Filtrado colaborativo (basado en usuarios e ítems)
* Modelos basados en contenido
* Sistema de scoring y ranking personalizado

El sistema está integrado en una aplicación web desarrollada con Django, 
permitiendo la generación de recomendaciones en un entorno real.

## 🧠 Técnicas utilizadas

El proyecto integra distintas técnicas de Ciencia de Datos:

* Filtrado colaborativo basado en ítems
* Similitud del coseno
* Factorización de matrices (conceptual)
* Modelos basados en contenido
* One-Hot Encoding de variables categóricas
* Normalización de variables numéricas
* Sistemas híbridos de recomendación
* Sistemas de scoring ponderado
* Ranking de resultados (Top-K)

## 📊 Datos utilizados

Los datos provienen de eventos generados por usuarios en la plataforma:

* Visualizaciones de productos
* Clics en tiendas y productos
* Búsquedas
* Favoritos
* Compras o alquileres

Cada interacción se transforma en una señal de preferencia mediante un sistema 
de ponderación, permitiendo construir un modelo de comportamiento del usuario.

## 🏗️ Arquitectura del sistema

El sistema está estructurado en los siguientes componentes:

* Procesamiento de datos (EDA y limpieza)
* Ingeniería de características (feature engineering)
* Modelo de recomendación híbrido
* Sistema de scoring y ranking
* API de integración con Django
* Base de datos relacional (SQLite)

## ⚙️ Flujo del sistema

1. Recolección de eventos de usuario
2. Procesamiento y limpieza de datos
3. Construcción de matriz usuario–ítem
4. Cálculo de similitudes (usuarios e ítems)
5. Generación de predicciones (CF + contenido)
6. Sistema híbrido de combinación de scores
7. Ranking final de recomendaciones (Top-K)

## 📈 Evaluación del modelo

El sistema se evalúa mediante métricas estándar de recomendación:

* Precision@K
* Recall@K
* Mean Average Precision (MAP)
* NDCG (Normalized Discounted Cumulative Gain)

Además, se considera la utilidad práctica del sistema dentro del marketplace, 
evaluando la relevancia de las recomendaciones generadas.

## 🛠️ Tecnologías utilizadas

* [Python 3.x](https://www.python.org/)
* [Django](https://www.djangoproject.com/)
* [Pandas](https://pandas.pydata.org/)
* [NumPy](https://numpy.org/)
* [SciPy](https://scipy.org/)
* [Scikit-learn](https://scikit-learn.org/)
* [SQLite](https://sqlite.org/)

## 📁 Estructura del repositorio

```
├── app/                     # Aplicación de Django
│   ├── services.py          # Implementación del sistema de recomendación
│   └── views.py             # API REST (peticiones GET, respuesta JSON)
├── data/                    # Datasets utilizados
│   ├── events.csv           # Dataset de interacciones
│   ├── items.csv            # Información de productos
│   └── users.csv            # Información de usuarios
├── notebooks/               # Desarrollo pipeline análisis y modelado
│   ├── 41_analisis.ipynb    # Análisis exploratorio de datos
│   ├── 42_desarrollo.ipynb  # Construcción del sistema
│   └── 43_evaluacion.ipynb  # Evaluación mediante métricas
├── tfg/                     # Proyecto de Django
│   ├── settings.py          # Configuración global
│   └── urls.py              # Definición de endpoints
├── manage.py                # Script de gestión de Django
├── README.md                # Documentación del proyecto
└── requirements.txt         # Librerías necesarias
```

## 📌 Autor

Saroi Pardavila Herrero

Trabajo Fin de Grado – Ciencia de Datos (UNIR)

## 📄 Nota

Este repositorio contiene el código desarrollado exclusivamente por el autor 
como parte del TFG. Todos los datos han sido tratados de forma anonimizada y 
utilizados únicamente con fines académicos.
