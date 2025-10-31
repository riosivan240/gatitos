import pandas as pd
import streamlit as st

felinos = pd.read_csv('felinos.csv')

st.title("Parte 1")

st.header("Datos que encontraron")
st.write("En esta base de datos de gatitos, primero revisé los valores únicos de algunas columnas para entender mejor qué tipo de información contenían. También exploré todas las columnas disponibles para ver cómo estaban organizados los datos. A partir de eso, hice algunos análisis y creé gráficos que ayudaron a visualizar mejor la información y a encontrar ciertos patrones o curiosidades dentro del conjunto de datos.")

# Filas y columnas
filas, columnas = felinos.shape
with st.expander("¿Cuántas filas y columnas tiene el dataset de Felinos?"):
    st.write(f"Tiene {filas} filas y {columnas} columnas")

# Valores únicos
valores_genus = felinos['genus'].unique()
valores_state = felinos['stateProvince'].unique()

with st.expander("¿Cuáles son los valores únicos de la columna genus?"):
    st.write(valores_genus)

with st.expander("¿Cuáles son los valores únicos de la columna stateProvince?"):
    st.write(valores_state)

with st.expander("¿Cuáles son los nombres de las columnas?"):
    st.write(felinos.columns)

