import pandas as pd
import streamlit as st
import gspread
from google.oauth2.service_account import Credentials

# --- CONFIGURAR TU GOOGLE SHEET ---
SPREADSHEET_ID = "1KwgnDRMqzqYBgsedOpHc6Bz4zkY9pzVMx2wpFZmALFE"
SHEET_NAME = "Stock"

# --- CONEXIÓN CON GOOGLE SHEETS ---
SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
creds = Credentials.from_service_account_info(
    st.secrets["gcp_service_account"], scopes=SCOPES
)
gc = gspread.authorize(creds)
sheet = gc.open_by_key(SPREADSHEET_ID).worksheet(SHEET_NAME)


def load_stock_dataframe() -> pd.DataFrame:
    data = sheet.get_all_records()
    return pd.DataFrame(data)


def render_landing(df: pd.DataFrame) -> None:
    st.markdown(
        """
        <style>
            .hero {
                background: linear-gradient(120deg, #0f172a, #1e293b 60%, #334155);
                color: #fff;
                padding: 2.2rem;
                border-radius: 18px;
                margin-bottom: 1.2rem;
            }
            .hero h1 {
                margin-bottom: 0.5rem;
            }
            .hero p {
                margin-bottom: 0;
                font-size: 1.05rem;
                opacity: 0.9;
            }
            .info-card {
                background: #f8fafc;
                border-radius: 14px;
                padding: 1.1rem;
                border: 1px solid #e2e8f0;
                margin-bottom: 0.8rem;
            }
            .cta {
                border-radius: 14px;
                background: #ecfeff;
                border: 1px solid #67e8f9;
                padding: 1rem;
                margin-top: 1rem;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class='hero'>
            <h1>🚗 Agencia de Autos Usados</h1>
            <p>Comprá con confianza: unidades seleccionadas, asesoramiento personalizado y financiación a medida.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2, c3 = st.columns(3)
    c1.metric("Vehículos disponibles", len(df))
    c2.metric("Años en el rubro", "+12")
    c3.metric("Clientes satisfechos", "+1.500")

    st.subheader("¿Por qué elegirnos?")
    cols = st.columns(3)
    cols[0].markdown(
        """
        <div class='info-card'>
            <h4>✅ Unidades verificadas</h4>
            <p>Revisión mecánica y documentación al día en cada publicación.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    cols[1].markdown(
        """
        <div class='info-card'>
            <h4>💳 Financiación flexible</h4>
            <p>Opciones adaptadas a tu presupuesto con aprobación ágil.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    cols[2].markdown(
        """
        <div class='info-card'>
            <h4>🔁 Tomamos tu usado</h4>
            <p>Recibimos tu vehículo como parte de pago a valor competitivo.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.subheader("Modelos destacados")
    if not df.empty:
        preview_cols = [col for col in ["Marca", "Modelo", "Año", "Kilómetros", "Precio"] if col in df.columns]
        st.dataframe(df[preview_cols].head(8), use_container_width=True, hide_index=True)
    else:
        st.info("Todavía no hay vehículos publicados.")

    st.markdown(
        """
        <div class='cta'>
            <h4>📲 ¿Buscás un modelo específico?</h4>
            <p>Escribinos por WhatsApp y te enviamos las mejores opciones disponibles hoy.</p>
            <p><strong>WhatsApp:</strong> +54 9 11 1234-5678</p>
            <p><strong>Horario:</strong> Lunes a Sábado de 9:00 a 19:00</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_admin(df: pd.DataFrame) -> None:
    st.subheader("Panel de stock")

    search = st.text_input("🔍 Buscar por dominio o modelo:").upper()
    if search:
        filtered_df = df[
            df["Dominio"].astype(str).str.upper().str.contains(search)
            | df["Modelo"].astype(str).str.upper().str.contains(search)
        ]
    else:
        filtered_df = df

    st.dataframe(filtered_df, use_container_width=True, hide_index=True)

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
            st.success(
                "✅ Vehículo agregado correctamente. Recargá la página para verlo en la tabla."
            )


st.set_page_config(page_title="Agencia de Autos Usados", layout="wide")
df = load_stock_dataframe()

st.title("Stock & Landing - Agencia")
landing_tab, admin_tab = st.tabs(["🌐 Landing", "🛠️ Administración"])

with landing_tab:
    render_landing(df)

with admin_tab:
    render_admin(df)
