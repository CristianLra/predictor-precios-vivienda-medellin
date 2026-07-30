#API
from fastapi import FastAPI # Importa la clase principal de FastAPI para crear la aplicación
import joblib
import pandas as pd

app = FastAPI() # Crea la aplicación

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
modelo = joblib.load(os.path.join(BASE_DIR, '..', 'models', 'modelo_precio_vivienda.pkl'))    # Cargamos el modelo entrenado completo para poder usarlo en producción
columnas_modelo = joblib.load(os.path.join(BASE_DIR, '..', 'models', 'columnas_modelo.pkl'))  # Cargamos la lista de columnas usadas en el modelo para poder usarlas en producción


# Definir que datos va a recibir la API para hacer la predicción, usando Pydantic para validar los datos de entrada
from pydantic import BaseModel

class PropiedadInput(BaseModel):
     # Plantilla que describe los datos que se van a recibir para hacer la predicción, si no se envían los datos en este formato, la API devuelve un error
    area: float
    rooms: float
    baths: float
    garages: float
    age: float
    stratum: int
    administration_price: float
    latitude: float
    longitude: float
    neighbourhood_agrupado: str
    property_type: str

# Función que transforma los datos crudos al formato que el modelo espera
def preparar_datos(propiedad: PropiedadInput):
    # Convierte el objeto recibido en una tabla de una sola fila, en el mismo formato
    # (127 columnas) que espera el modelo, igual que hicimos en el notebook de entrenamiento
    datos = pd.DataFrame([propiedad.model_dump()]) # Convierte el objeto de Pydantic en un diccionario normal de Python y luego en un DataFrame de pandas
 
    datos = pd.get_dummies(datos, columns=['neighbourhood_agrupado', 'property_type'])
 
    datos = datos.reindex(columns=columnas_modelo, fill_value=0) # reordena las columnas faltantes y rellena con 0 las que no existan en los datos de entrada, para que coincida con el formato del modelo
 
    return datos

#Crea ruta principal de la API en FastAPI, que devuelve un mensaje de que la API está funcionando
@app.get("/")
def inicio():
    return {"mensaje": "API de predicción de precios de vivienda en Medellín funcionando"} 

# Endpoint que junta todo y devuelve la predicción del precio de la vivienda en Medellín, usando el modelo entrenado
@app.post("/predecir") 
def predecir_precio(propiedad: PropiedadInput): # Recibe los datos de la vivienda en el formato definido por la clase PropiedadInput
    datos = preparar_datos(propiedad) # Prepara los datos para que coincidan con el formato que espera el modelo
    
    prediccion = modelo.predict(datos) 
    
    precio_predicho = float(prediccion[0]) # Convierte la predicción a un número flotante para que sea más fácil de manejar en el frontend
    
    return {"precio_predicho": precio_predicho} # Devuelve la predicción en formato JSON, que es el formato que espera el frontend

r'''
   Arranque de FastAPI (Terminal)
   venv\Scripts\Activate.ps1
   cd src
   uvicorn main:app --reload
   Entrar a http://127.0.0.1:8000/docs en Navegador
'''
