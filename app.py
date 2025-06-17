
import streamlit as st
import pandas as pd
import gspread
from google.oauth2.service_account import Credentials

# --- CONFIGURAR TU GOOGLE SHEET ---
SPREADSHEET_ID = "1KwgnDRMqzqYBgsedOpHc6Bz4zkY9pzVMx2wpFZmALFE"
SHEET_NAME = "Stock"

# --- CONEXIÓN CON GOOGLE SHEETS ---
SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
creds = Credentials.from_service_account_info(st.secrets["gcp_service_account"], scopes=SCOPES)
gc = gspread.authorize(creds)
sheet = gc.open_by_key(SPREADSHEET_ID).worksheet(SHEET_NAME)

data = sheet.get_all_records()
df = pd.DataFrame(data)

st.set_page_config(page_title="Stock de Vehículos", layout="wide")
st.title("🚗 Stock de Vehículos - Agencia")

# --- BÚSQUEDA ---
search = st.text_input("🔍 Buscar por dominio o modelo:").upper()
if search:
    filtered_df = df[df["Dominio"].str.upper().str.contains(search) | df["Modelo"].str.upper().str.contains(search)]
else:
    filtered_df = df

st.dataframe(filtered_df, use_container_width=True)

st.markdown("---")
st.subheader("➕ Cargar nuevo vehículo")

with st.form("nuevo_vehiculo"):
    col1, col2, col3 = st.columns(3)
    with col1:
        dominio = st.text_input("Dominio").upper()
        marca = st.text_input("Marca")
    with col2:
        modelo = st.text_input("Modelo")
        anio = st.text_input("Año")
    with col3:
        kms = st.text_input("Kilómetros")
        precio = st.text_input("Precio")
    imagen = st.text_input("URL de la imagen (opcional)")

    submitted = st.form_submit_button("Cargar vehículo")
    if submitted:
        nueva_fila = [dominio, marca, modelo, anio, kms, precio, imagen]
        sheet.append_row(nueva_fila)
        st.success("✅ Vehículo agregado correctamente. Recargá la página para verlo en la tabla.")
