import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="Clima en Tiempo Real",
    page_icon="🌤️",
    layout="wide"
)

st.title("🌤️ Consulta del Clima")
st.write("Aplicación desarrollada con Streamlit utilizando Open-Meteo.")

# Ciudades con coordenadas
ciudades = {
    "Tegucigalpa": (14.0723, -87.1921),
    "San Pedro Sula": (15.5042, -88.0250),
    "La Ceiba": (15.7703, -86.7919),
    "Choluteca": (13.3003, -87.1908),
    "Comayagua": (14.4528, -87.6376)
}

ciudad = st.selectbox("Seleccione una ciudad", list(ciudades.keys()))

lat, lon = ciudades[ciudad]

url = (
    f"https://api.open-meteo.com/v1/forecast?"
    f"latitude={lat}&longitude={lon}"
    "&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
    "&hourly=temperature_2m"
    "&forecast_days=1"
)

respuesta = requests.get(url)

if respuesta.status_code == 200:

    datos = respuesta.json()

    actual = datos["current"]

    st.subheader(f"Clima actual en {ciudad}")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "🌡️ Temperatura",
        f'{actual["temperature_2m"]} °C'
    )

    c2.metric(
        "💧 Humedad",
        f'{actual["relative_humidity_2m"]}%'
    )

    c3.metric(
        "🌬️ Viento",
        f'{actual["wind_speed_10m"]} km/h'
    )

    st.divider()

    st.subheader("Temperatura durante el día")

    horas = datos["hourly"]["time"]
    temperaturas = datos["hourly"]["temperature_2m"]

    df = pd.DataFrame({
        "Hora": horas,
        "Temperatura": temperaturas
    })

    st.line_chart(df.set_index("Hora"))

    with st.expander("Ver datos completos"):
        st.dataframe(df)

else:
    st.error("No fue posible obtener la información.")