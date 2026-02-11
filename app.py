import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(page_title="Tienda Electrodomésticos", layout="wide")

productos_data = [
    {"Nombre": "Refrigeradora", "Precio": 18000, "Categoría": "Línea Blanca"},
    {"Nombre": "Lavadora", "Precio": 12500, "Categoría": "Línea Blanca"},
    {"Nombre": "Microondas", "Precio": 3500, "Categoría": "Cocina"},
    {"Nombre": "Licuadora", "Precio": 1200, "Categoría": "Cocina"},
    {"Nombre": "Aire Acondicionado", "Precio": 15000, "Categoría": "Climatización"},
    {"Nombre": "Plancha", "Precio": 800, "Categoría": "Hogar"},
    {"Nombre": "Televisor 55'", "Precio": 11000, "Categoría": "Electrónica"},
    {"Nombre": "Cafetera", "Precio": 1500, "Categoría": "Cocina"}
]
df_productos = pd.DataFrame(productos_data)

st.title("Tienda de Electrodomésticos - Examen I Parcial")

st.header("1. Catálogo de Productos")
precio_max = st.slider("Filtrar por precio máximo (L.)", 0, 20000, 20000)
df_filtrado = df_productos[df_productos["Precio"] <= precio_max]
st.table(df_filtrado)

st.divider()

st.header("2. Selección de Producto y Cliente")
c1, c2 = st.columns(2)

with c1:
    producto_seleccionado = st.selectbox(
        "Seleccione un producto:",
        df_productos["Nombre"],
        key="producto"
    )
    cantidad = st.number_input("Cantidad:", min_value=1, value=1)

with c2:
    nombre_cliente = st.text_input("Nombre del Cliente:")
    rtn = st.text_input("RTN / Identidad:")



info_p = df_productos[df_productos["Nombre"] == producto_seleccionado].iloc[0]
p_unitario = info_p["Precio"]
subtotal_linea = p_unitario * cantidad

st.divider()
st.subheader("3. Resumen del Producto Seleccionado")

with st.container(border=True, key="resumen_producto"):
    col_l, col_r = st.columns([2, 1])
    
    with col_l:
        st.write(f"**Producto:** {producto_seleccionado}")
        st.write(f"**Categoría:** {info_p['Categoría']}")
        st.write(f"**Cantidad:** {cantidad}")
    
    with col_r:
        st.write("**Precio Unitario:**")
        st.write(f"L. {p_unitario:,.2f}")
        st.write("**Subtotal:**")
        st.subheader(f"L. {subtotal_linea:,.2f}")

st.divider()
st.header("4. Resumen de Facturación")

isv = subtotal_linea * 0.15
total = subtotal_linea + isv

with st.container(border=True):
    col_a, col_b = st.columns(2)
    col_a.write(f"**Cliente:** {nombre_cliente}")
    col_a.write(f"**RTN:** {rtn}")
    col_b.write(f"**Fecha:** {date.today()}")
    
    st.write("---")
    st.write(f"Detalle: {cantidad} x {producto_seleccionado}")
    
    col_f1, col_f2 = st.columns([3, 1])
    with col_f2:
        st.write(f"Subtotal: L. {subtotal_linea:,.2f}")
        st.write(f"ISV (15%): L. {isv:,.2f}")
        st.subheader(f"Total: L. {total:,.2f}")

if st.button("Confirmar Compra"):
    st.balloons()
    st.success("Factura procesada correctamente.")
