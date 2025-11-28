import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Avistamientos mensuales de felinos")

# Cargar datos
df = pd.read_csv("felinos.csv")

# Diccionario para convertir número → nombre del mes
meses = {
    1: "Enero", 2: "Febrero", 3: "Marzo", 4: "Abril",
    5: "Mayo", 6: "Junio", 7: "Julio", 8: "Agosto",
    9: "Septiembre", 10: "Octubre", 11: "Noviembre", 12: "Diciembre"
}

# Crear nueva columna con el nombre del mes
df["Mes"] = df["month"].map(meses)

# Aquí usamos groupby
conteo = df.groupby("Mes").size().reset_index(name="Avistamientos")

# Ordenar los meses en el orden correcto
conteo["Mes"] = pd.Categorical(conteo["Mes"], categories=list(meses.values()), ordered=True)
conteo = conteo.sort_values("Mes")

# Mostrar el gráfico
fig = px.line(conteo, x="Mes", y="Avistamientos",
             title="Avistamientos mensuales de felinos")

st.plotly_chart(fig)


