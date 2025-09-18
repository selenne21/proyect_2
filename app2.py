import streamlit as st
import pandas as pd 
import matplotlib.pyplot as plt
import plotly.express as px
import geopandas as gpd
st.set_page_config(page_title="Mi primer proyecto", page_icon="🎀")


# Cargar datos
data = pd.read_csv("data/munis.csv")
#crear una lista
munis = data["entidad"].unique().tolist()

# Título
st.title("El recaudo coquette esta aqui gente🪄")
# muestra unsa lista desplegable para que el usuario escoja el municipio
mun = st.selectbox("seleccion de municipio", munis)
# se crea una dataframe solo con los datos del departamento seleccionado
filtro = data[data["entidad"] == mun]
#agrupa por clasificacion general, suma el total de recaudo por cada grupo, calcula el porcentaje del grupo del total
gen = (
    filtro
    .groupby("clas_gen")["total_recaudo"]
    .sum()
)

total_gen = gen.sum()
gen = (gen / total_gen).round(2)

# clasificacion mas especifica
det = (
    filtro
    .groupby("clasificacion_ofpuj")["total_recaudo"]
    .sum()
)

total_det = det.sum()
det = (det / total_det).round(2)
#grafico de pastel
fig = px.pie(
    gen, 
    values=gen.values,
    names=gen.index,
    title="Pie Chart con Plotly",
    color_discrete_sequence=["#C08497", "#4C86A8", "#83B692"]
)

# Cambiar el color del texto (etiquetas) a un tono oscuro
fig.update_traces(textfont=dict(color="#1C1F33"))

# Mostrar en Streamlit
st.plotly_chart(fig)


# ahora un grafico con la informacion mas detallada
fig, ax = plt.subplots(figsize=(10, 6), facecolor='none')  # ← sin fondo general

# Tus colores personalizados
colores = ["#C08497", "#4C86A8", "#83B692", "#B68CB8", "#1C1F33"]

# Gráfico de barras
ax.bar(
    det.index,
    det.values,
    color=colores
)

# Quitar fondo del área del gráfico
ax.set_facecolor("none")  # ← sin fondo dentro del área del gráfico

# Quitar bordes innecesarios
for spine in ax.spines.values():
    spine.set_visible(False)

# Quitar líneas del eje Y
ax.tick_params(left=False, bottom=False)

# Título y etiquetas limpias
ax.set_title("Distribución detallada del recaudo", fontsize=16, fontweight='bold')
ax.set_ylabel("Proporción del total", fontsize=12)
ax.set_xlabel("Clasificación específica", fontsize=12)
plt.xticks(rotation=30, ha='right', fontsize=10)

# Valores encima de cada barra
for i, valor in enumerate(det.values):
    ax.text(i, valor + 0.01, f"{valor:.2f}", ha='center', fontsize=10)

# Mostrar en Streamlit
st.pyplot(fig)
# grafico detrallado 
# Agrupar los datos por clasificaciones general y específica
fin = (
    filtro
    .groupby(["clas_gen", "clasificacion_ofpuj"])["total_recaudo"]
    .sum()
    .reset_index()
)

# Crear treemap con tus colores personalizados
fig = px.treemap(
    fin,
    path=[px.Constant("total"), "clas_gen", "clasificacion_ofpuj"],
    values="total_recaudo",
    color_discrete_sequence=["#C08497", "#4C86A8", "#83B692", "#B68CB8", "#1C1F33"]
)

# Mostrar en Streamlit
st.plotly_chart(fig)









