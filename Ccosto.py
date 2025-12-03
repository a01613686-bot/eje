import numpy as np
import streamlit as st
import pandas as pd
from sklearn import datasets
from sklearn.tree import DecisionTreeClassifier


st.write(''' # Predicción del costo de una actividad ''')
st.image("fotogastos.jpg", caption="Predicción del costo de una actividad.")

st.header('Datos de la actividad')

def user_input_features():
  
    Numero = st.number_input('Número de actividad:', min_value=0, max_value=1000, value=1, step=1)
    Presupuesto = st.number_input('Presupuesto (en pesos):', min_value=0.0, max_value=5000.0, value=100.0, step=1.0)
    Tiempo_invertido_minutos = st.number_input('Tiempo invertido (minutos):', min_value=0, max_value=240, value=60, step=1)
    Tipo = st.selectbox('Tipo de actividad:', 
                        ['Alimentos y Salud', 'Academico', 'Entretenimiento y Ocio', 'Ejercicio y Deporte', 'Transporte'])
    Momento = st.selectbox('Momento del día:', ['Manana', 'Tarde', 'Noche'])
    No_de_personas = st.number_input('Número de personas:', min_value=1, max_value=25, value=1, step=1)

    tipo_map = {
        'Alimentos y Salud': 0,
        'Academico': 1,
        'Entretenimiento y Ocio': 2,
        'Ejercicio y Deporte': 3,
        'Transporte': 4
    }
    momento_map = {
        'Manana': 0,
        'Tarde': 1,
        'Noche': 2
    }

    user_input_data = {
        'Numero': Numero,
        'Presupuesto': Presupuesto,
        'Tiempo invertido minutos': Tiempo_invertido_minutos,
        'Tipo': tipo_map[Tipo],
        'Momento': momento_map[Momento],
        'No de personas': No_de_personas
    }

    features = pd.DataFrame(user_input_data, index=[0])
    return features

df = user_input_features()

b0 = 23.32584706955265
b1 = np.array([-6.26750466e-02, 9.07489655e-01, -8.16411602e-01, 6.41600904e+01, -1.49967859e+01, 1.13196431e+01])

prediccion = b0 + np.dot(b1, df.iloc[0].values)
datos =  pd.read_csv('Datosgood.csv', encoding='latin-1')

st.subheader('Cálculo del costo estimado')
st.write(f'El costo estimado de la actividad es: **${prediccion:.2f}**')
