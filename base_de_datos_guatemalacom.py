import glob
import os
import pandas as pd
import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Proyecto de Investigación de Mercado & Prospección Comercial", layout="wide")
st.title("Base de Datos, Investigación de Mercado & Prospección Comercial")

# Buscar automáticamente todos los archivos .csv en la carpeta actual
ruta_carpeta = os.path.dirname(os.path.abspath(__file__))
archivos_csv = sorted(glob.glob(os.path.join(ruta_carpeta, "*.csv")))

if not archivos_csv:
  st.error("No se encontraron archivos .csv en la carpeta del proyecto.")
  st.stop()

# Crear nombres limpios para el menú (quitando "Prospección Comercial - " y ".csv")
nombres_limpios = {
    os.path.basename(ruta)
    .replace("Prospección Comercial - ", "")
    .replace(".csv", ""): ruta
    for ruta in archivos_csv
}

# --- BARRA LATERAL ---
st.sidebar.header("Categorías")
categoria_elegida = st.sidebar.selectbox(
    "Selecciona una tabla:", list(nombres_limpios.keys())
)
archivo_seleccionado = nombres_limpios[categoria_elegida]

st.sidebar.divider()
st.sidebar.header("Filtros")
busqueda = st.sidebar.text_input("Buscar marca o palabra clave:")

# Cargar la tabla seleccionada
df = pd.read_csv(archivo_seleccionado)

# Filtrar si hay búsqueda
if busqueda:
  mascara = df.apply(
      lambda fila: fila.astype(str).str.contains(busqueda, case=False).any(),
      axis=1,
  )
  df_mostrar = df[mascara]
else:
  df_mostrar = df

# --- TABLA EDITABLE ---
st.subheader(f"📁 {categoria_elegida} ({len(df_mostrar)} registros)")
df_editado = st.data_editor(
    df_mostrar,
    num_rows="dynamic",
    use_container_width=True,
    key=f"editor_{categoria_elegida}",
)

# --- BOTÓN GUARDAR ---
if st.button("💾 Guardar cambios", type="primary"):
  if busqueda:
    st.warning("Borra el texto del buscador antes de guardar.")
  else:
    df_editado.to_csv(archivo_seleccionado, index=False)
    st.success(f"¡Cambios guardados en {categoria_elegida}!")