# Predictor de Precios de Vivienda en Medellín

Modelo de Machine Learning que predice el precio de una propiedad en Medellín a partir de sus características (área, ubicación, habitaciones, estrato, etc.), expuesto a través de una API REST construida con FastAPI.

## Arquitectura del proyecto

```
Dataset (Kaggle) → Limpieza y EDA (Pandas) → Modelo (Scikit-Learn) → API (FastAPI) → Despliegue en la nube
```

## Resultados del modelo

Se entrenaron y compararon dos modelos: una Regresión Lineal como baseline, y un Random Forest ajustado para evitar overfitting.

| Modelo | R² (test) | Observaciones |
|---|---|---|
| Regresión Lineal | 0.702 | Baseline simple |
| Random Forest (ajustado) | **0.847** | Modelo final, sin overfitting significativo (R² train 0.933) |

**Variable más influyente:** el área de la propiedad concentra ~79% de la importancia en las predicciones del modelo, seguida por el estrato, número de garajes y ubicación geográfica.

## Dataset

Datos de propiedades en venta en Medellín (2023), obtenidos de [Kaggle - Medellín Properties](https://www.kaggle.com/datasets/cesaregr/medelln-properties). Incluye ubicación, tipo de propiedad, precio, habitaciones, baños, área, cuota de administración, antigüedad, garajes y estrato.

## Proceso de limpieza de datos

- Eliminación de filas duplicadas.
- Corrección de outliers extremos en precio y área (filtrado por percentil 99.5%).
- Normalización de texto en nombres de barrios (minúsculas, sin espacios sobrantes).
- Agrupación de barrios poco frecuentes (menos de 20 propiedades) en categoría "otros", para reducir ruido en el encoding.
- Imputación de valores nulos: mediana para variables numéricas continuas, 0 para garajes (ausencia de dato interpretada como "sin garaje").
- Conversión de variables categóricas a numéricas mediante one-hot encoding.

## Tecnologías usadas

- **Python** — lenguaje principal
- **Pandas / NumPy** — limpieza y manipulación de datos
- **Scikit-Learn** — entrenamiento y evaluación del modelo
- **Matplotlib / Seaborn** — visualización y análisis exploratorio
- **FastAPI** — API REST para servir el modelo
- **Uvicorn** — servidor ASGI para correr la API
- **Joblib** — serialización del modelo entrenado

## API en vivo

La API está desplegada y funcionando en Render:

🔗 **[https://predictor-precios-vivienda-medellin.onrender.com/docs](https://predictor-precios-vivienda-medellin.onrender.com/docs)**

> **Nota:** el servicio corre en el plan gratuito de Render, que "duerme" tras un rato de inactividad. Si la primera petición tarda 30-50 segundos en responder, es normal — el servidor se está reactivando.

## Cómo correr el proyecto localmente

1. Clona el repositorio:
```bash
git clone https://github.com/CristianLra/predictor-precios-vivienda-medellin.git
cd predictor-precios-vivienda-medellin
```

2. Crea y activa un entorno virtual:
```bash
python -m venv venv
venv\Scripts\Activate.ps1   # Windows
source venv/bin/activate    # Mac/Linux
```

3. Instala las dependencias:
```bash
pip install -r requirements.txt
```

4. Corre la API:
```bash
cd src
uvicorn main:app --reload
```

5. Abre `http://127.0.0.1:8000/docs` para probar el endpoint de predicción de forma interactiva.

## Ejemplo de uso de la API

**Endpoint:** `POST /predecir`

**Cuerpo de la petición:**
```json
{
  "area": 80,
  "rooms": 3,
  "baths": 2,
  "garages": 1,
  "age": 2,
  "stratum": 4,
  "administration_price": 300000,
  "latitude": 6.21,
  "longitude": -75.57,
  "neighbourhood_agrupado": "laureles",
  "property_type": "apartamento"
}
```

**Respuesta:**
```json
{
  "precio_predicho": 466978296.15
}
```

## Estructura del repositorio

```
predictor-vivienda-medellin/
├── data/raw/          # Dataset original
├── notebooks/         # Exploración, limpieza y entrenamiento del modelo
├── src/                # Código de la API (FastAPI)
├── models/             # Modelo entrenado y columnas serializadas (.pkl)
├── requirements.txt    # Dependencias del proyecto
└── README.md
```

## Próximos pasos

- Pruebas automatizadas para el endpoint de predicción.
- Exploración de modelos de Gradient Boosting para mejorar el desempeño.
- Interfaz web simple para consumir la API sin usar `/docs`.

## Autor

Cristian Lopera — proyecto desarrollado como parte de mi transición hacia Machine Learning / IA aplicada, con el objetivo de aplicar a prácticas en empresas de tecnología en Medellín.