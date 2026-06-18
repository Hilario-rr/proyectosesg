#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Jun 17 14:46:20 2026

@author: hilariorodriguezruz
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import os

def load_data(file_path="ibex_returns.csv"):
    """
    Carga los datos de retornos desde un archivo CSV.
    Asegúrate de que el CSV tenga columnas 'Date' y 'Returns'.
    """
    if not os.path.exists(file_path):
        st.error(f"Error: El archivo '{file_path}' no se encuentra en la misma carpeta que el script.")
        st.stop() # Detiene la ejecución si el archivo no existe

    try:
        df = pd.read_csv(file_path)
        # Asegúrate de que la columna de fechas sea de tipo datetime
        df['Date'] = pd.to_datetime(df['Date'])
        # Ordena por fecha para asegurar la correcta visualización
        df = df.sort_values('Date')
        # Establece la fecha como índice para facilitar el manejo de series temporales
        df.set_index('Date', inplace=True)
        return df
    except KeyError as e:
        st.error(f"Error al leer el CSV: Falta una columna esperada. Asegúrate de tener 'Date' y 'Returns'. Detalle: {e}")
        st.stop()
    except Exception as e:
        st.error(f"Ocurrió un error al cargar o procesar el archivo CSV: {e}")
        st.stop()

def app():
    st.set_page_config(layout="wide")
    st.title("📈 Evolución Diaria de Retornos del IBEX 35")
    st.markdown("---")

    st.write("Cargando datos históricos de retornos diarios del IBEX 35 (últimos 20 años)...")

    # Cargar los datos
    df_returns = load_data()

    if df_returns is not None:
        st.success(f"Datos cargados exitosamente. Rango de fechas: {df_returns.index.min().strftime('%Y-%m-%d')} a {df_returns.index.max().strftime('%Y-%m-%d')}")

        st.subheader("Primeras filas de los datos")
        st.dataframe(df_returns.head())

        # Gráfico de la evolución de retornos diarios
        st.subheader("Gráfico de Retornos Diarios del IBEX 35")

        # Uso de Plotly para un gráfico interactivo
        fig = px.line(df_returns, x=df_returns.index, y='Returns', 
                      title='Retornos Diarios del IBEX 35',
                      labels={'index': 'Fecha', 'Returns': 'Retorno Diario'},
                      hover_data={'index': "|%Y-%m-%d", 'Returns': ":.4f"}) # Formato de tooltip

        fig.update_xaxes(
            rangeselector=dict(
                buttons=list([
                    dict(count=1, label="1m", step="month", stepmode="backward"),
                    dict(count=6, label="6m", step="month", stepmode="backward"),
                    dict(count=1, label="1y", step="year", stepmode="backward"),
                    dict(count=5, label="5y", step="year", stepmode="backward"),
                    dict(step="all")
                ])
            )
        )
        fig.update_layout(hovermode="x unified") # Mejora la experiencia de hover
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("---")
        st.info("Este dashboard muestra los retornos diarios del IBEX 35. Puedes usar el selector de rango en el gráfico para explorar diferentes períodos.")

        # Opcional: Mostrar estadísticas básicas
        st.subheader("Estadísticas Descriptivas de los Retornos Diarios")
        st.dataframe(df_returns['Returns'].describe().to_frame())


if __name__ == "__main__":
    app()