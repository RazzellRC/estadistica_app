import streamlit as st
import pandas as pd
import numpy as np


def render_medidas_especiales(df_base, modo_analisis, tam_muestra, obtener_datos_trabajo, obtener_columnas_numericas):
    st.markdown('<div class="section-title">Medidas especiales</div>', unsafe_allow_html=True)

    if df_base is None:
        st.markdown("""
        <div class="card">
        Primero debes cargar un archivo antes de usar este módulo.
        </div>
        """, unsafe_allow_html=True)
        return

    df_trabajo = obtener_datos_trabajo(df_base, modo_analisis, tam_muestra)
    columnas_numericas = obtener_columnas_numericas(df_trabajo)

    if len(columnas_numericas) == 0:
        st.error("La hoja no contiene columnas numéricas. Este módulo solo permite trabajar con datos numéricos.")
        return

    st.markdown("""
    <div class="card-green">
    Este módulo calcula media móvil, media geométrica y media armónica para una variable numérica.
    Además muestra la fórmula usada y una explicación del procedimiento.
    </div>
    """, unsafe_allow_html=True)

    columna = st.selectbox("Selecciona la columna numérica", columnas_numericas, key="esp_col")
    ventana = st.number_input("Tamaño de la media móvil", min_value=2, value=4, step=1)

    serie = pd.to_numeric(df_trabajo[columna], errors="coerce").dropna()

    if len(serie) < ventana:
        st.warning("La cantidad de datos es menor que el tamaño de la ventana de la media móvil.")
        return

    media_movil = serie.rolling(window=ventana).mean()

    serie_positiva = serie[serie > 0]
    media_geom = np.exp(np.mean(np.log(serie_positiva))) if len(serie_positiva) > 0 else None

    serie_no_cero = serie[serie != 0]
    media_arm = len(serie_no_cero) / np.sum(1 / serie_no_cero) if len(serie_no_cero) > 0 else None

    resultados = pd.DataFrame({
        "Medida": ["Media móvil", "Media geométrica", "Media armónica"],
        "Resultado": [
            round(media_movil.dropna().iloc[0], 4) if not media_movil.dropna().empty else "No disponible",
            round(media_geom, 4) if media_geom is not None else "No disponible",
            round(media_arm, 4) if media_arm is not None else "No disponible"
        ]
    })

    st.markdown("### Resultados")
    st.dataframe(resultados, use_container_width=True)

    st.markdown("### Cómo se obtuvo")
    c1, c2 = st.columns(2)

    with c1:
        st.markdown(f"""
        <div class="card">
        <b>Variable analizada:</b> {columna}<br>
        <b>Cantidad de datos utilizados:</b> {len(serie)}<br>
        <b>Modo de análisis:</b> {modo_analisis}
        </div>
        """, unsafe_allow_html=True)

        st.markdown("**Primeros datos utilizados**")
        st.dataframe(serie.head(10).reset_index(drop=True), use_container_width=True)

        st.markdown("**Media móvil**")
        st.write(f"Se obtuvo promediando bloques consecutivos de {ventana} datos.")
        st.code("=PROMEDIO(rango_móvil)", language="excel")

        st.markdown("**Media geométrica**")
        st.latex(r"G = \sqrt[n]{x_1 \cdot x_2 \cdot x_3 \cdots x_n}")
        st.code("=MEDIA.GEOM(rango)", language="excel")
        st.write("Se usa cuando se quiere un promedio multiplicativo de los datos.")

        st.markdown("**Media armónica**")
        st.latex(r"H = \frac{n}{\sum \frac{1}{x_i}}")
        st.code("=MEDIA.ARMO(rango)", language="excel")
        st.write("Se usa cuando se trabaja con razones, tasas o promedios inversos.")

    with c2:
        st.markdown("**Primeros resultados de la media móvil**")
        st.dataframe(media_movil.dropna().head(10).reset_index(drop=True), use_container_width=True)

        st.markdown("**Resultado final**")
        st.write(f"Media móvil inicial: {round(media_movil.dropna().iloc[0], 4) if not media_movil.dropna().empty else 'No disponible'}")
        st.write(f"Media geométrica: {round(media_geom, 4) if media_geom is not None else 'No disponible'}")
        st.write(f"Media armónica: {round(media_arm, 4) if media_arm is not None else 'No disponible'}")

    st.markdown(f"""
    <div class="tag-box">Modo actual: {modo_analisis}</div>
    """, unsafe_allow_html=True)


def render_distribucion_frecuencias(df_base, modo_analisis, tam_muestra, obtener_datos_trabajo, obtener_columnas_numericas):
    st.markdown('<div class="section-title">Distribución de frecuencias</div>', unsafe_allow_html=True)

    if df_base is None:
        st.markdown("""
        <div class="card">
        Primero debes cargar un archivo antes de usar este módulo.
        </div>
        """, unsafe_allow_html=True)
        return

    df_trabajo = obtener_datos_trabajo(df_base, modo_analisis, tam_muestra)
    columnas_numericas = obtener_columnas_numericas(df_trabajo)

    if len(columnas_numericas) == 0:
        st.error("La hoja no contiene columnas numéricas. Este módulo solo permite trabajar con datos numéricos.")
        return

    st.markdown("""
    <div class="card-green">
    Este módulo construye una tabla de distribución de frecuencias agrupando los datos en intervalos o clases.
    </div>
    """, unsafe_allow_html=True)

    columna = st.selectbox("Selecciona la columna numérica", columnas_numericas, key="freq_col")
    clases = st.number_input("Cantidad de clases o intervalos", min_value=2, value=10, step=1)

    serie = pd.to_numeric(df_trabajo[columna], errors="coerce").dropna()

    minimo = serie.min()
    maximo = serie.max()
    rango = maximo - minimo
    amplitud = rango / clases if clases > 0 else 0

    bins = np.linspace(minimo, maximo, int(clases) + 1)
    categorias = pd.cut(serie, bins=bins, include_lowest=True)
    frecuencia = categorias.value_counts().sort_index()

    tabla = pd.DataFrame({
        "Clase": [f"{i+1}" for i in range(len(frecuencia))],
        "Intervalo": [str(i) for i in frecuencia.index],
        "Frecuencia absoluta": frecuencia.values
    })

    tabla["Frecuencia relativa"] = (tabla["Frecuencia absoluta"] / tabla["Frecuencia absoluta"].sum()).round(4)
    tabla["Frecuencia acumulada"] = tabla["Frecuencia absoluta"].cumsum()
    tabla["Frecuencia relativa acumulada"] = tabla["Frecuencia relativa"].cumsum().round(4)

    st.markdown("### Resultados")
    st.dataframe(tabla, use_container_width=True)

    st.markdown("### Cómo se obtuvo")
    c1, c2 = st.columns(2)

    with c1:
        st.markdown(f"""
        <div class="card">
        <b>Variable analizada:</b> {columna}<br>
        <b>Cantidad de datos utilizados:</b> {len(serie)}<br>
        <b>Valor mínimo:</b> {round(minimo, 4)}<br>
        <b>Valor máximo:</b> {round(maximo, 4)}<br>
        <b>Rango:</b> {round(rango, 4)}<br>
        <b>Cantidad de clases:</b> {clases}<br>
        <b>Amplitud aproximada:</b> {round(amplitud, 4)}
        </div>
        """, unsafe_allow_html=True)

        st.markdown("**Procedimiento**")
        st.write("Primero se identificó el valor mínimo y máximo de la variable.")
        st.write("Luego se calculó el rango restando el mínimo al máximo.")
        st.write("Después se dividió el rango entre la cantidad de clases para obtener la amplitud aproximada.")
        st.write("Finalmente se construyeron los intervalos y se contó cuántos datos caen dentro de cada uno.")

    with c2:
        st.markdown("**Fórmulas en Excel relacionadas**")
        st.code("=MIN(rango)", language="excel")
        st.code("=MAX(rango)", language="excel")
        st.code("=MAX(rango)-MIN(rango)", language="excel")
        st.write("La tabla final se construye agrupando los datos por intervalos y contando la frecuencia de cada clase.")

    st.markdown(f"""
    <div class="tag-box">Modo actual: {modo_analisis}</div>
    """, unsafe_allow_html=True)


def render_medidas_posicion(df_base, modo_analisis, tam_muestra, obtener_datos_trabajo, obtener_columnas_numericas):
    st.markdown('<div class="section-title">Medidas de posición</div>', unsafe_allow_html=True)

    if df_base is None:
        st.markdown("""
        <div class="card">
        Primero debes cargar un archivo antes de usar este módulo.
        </div>
        """, unsafe_allow_html=True)
        return

    df_trabajo = obtener_datos_trabajo(df_base, modo_analisis, tam_muestra)
    columnas_numericas = obtener_columnas_numericas(df_trabajo)

    if len(columnas_numericas) == 0:
        st.error("La hoja no contiene columnas numéricas. Este módulo solo permite trabajar con datos numéricos.")
        return

    st.markdown("""
    <div class="card-green">
    Este módulo calcula cuartiles, deciles y percentiles para ubicar los datos dentro de la distribución.
    </div>
    """, unsafe_allow_html=True)

    columna = st.selectbox("Selecciona la columna numérica", columnas_numericas, key="pos_col")
    serie = pd.to_numeric(df_trabajo[columna], errors="coerce").dropna()

    q1 = serie.quantile(0.25)
    q2 = serie.quantile(0.50)
    q3 = serie.quantile(0.75)

    deciles = {f"D{i}": serie.quantile(i / 10) for i in range(1, 10)}
    percentiles = {
        "P10": serie.quantile(0.10),
        "P25": serie.quantile(0.25),
        "P50": serie.quantile(0.50),
        "P75": serie.quantile(0.75),
        "P90": serie.quantile(0.90)
    }

    tabla_q = pd.DataFrame({
        "Medida": ["Q1", "Q2", "Q3"],
        "Valor": [round(q1, 4), round(q2, 4), round(q3, 4)]
    })

    tabla_d = pd.DataFrame({
        "Medida": list(deciles.keys()),
        "Valor": [round(v, 4) for v in deciles.values()]
    })

    tabla_p = pd.DataFrame({
        "Medida": list(percentiles.keys()),
        "Valor": [round(v, 4) for v in percentiles.values()]
    })

    st.markdown("### Cuartiles")
    st.dataframe(tabla_q, use_container_width=True)

    st.markdown("### Deciles")
    st.dataframe(tabla_d, use_container_width=True)

    st.markdown("### Percentiles")
    st.dataframe(tabla_p, use_container_width=True)

    st.markdown("### Cómo se obtuvo")
    c1, c2 = st.columns(2)

    with c1:
        st.markdown(f"""
        <div class="card">
        <b>Variable analizada:</b> {columna}<br>
        <b>Cantidad de datos utilizados:</b> {len(serie)}<br>
        <b>Modo de análisis:</b> {modo_analisis}
        </div>
        """, unsafe_allow_html=True)

        st.markdown("**Cuartiles**")
        st.write("Dividen los datos en 4 partes iguales.")
        st.code("=CUARTIL.INC(rango;1)", language="excel")
        st.code("=CUARTIL.INC(rango;2)", language="excel")
        st.code("=CUARTIL.INC(rango;3)", language="excel")

        st.markdown("**Deciles**")
        st.write("Dividen los datos en 10 partes iguales.")
        st.write("Se pueden obtener con percentiles equivalentes al 10%, 20%, ..., 90%.")

        st.markdown("**Percentiles**")
        st.write("Dividen los datos en 100 partes iguales.")
        st.code("=PERCENTIL.INC(rango;0,10)", language="excel")
        st.code("=PERCENTIL.INC(rango;0,25)", language="excel")
        st.code("=PERCENTIL.INC(rango;0,50)", language="excel")

    with c2:
        st.markdown("**Interpretación general**")
        st.write("Q1 indica el valor por debajo del cual está el 25% de los datos.")
        st.write("Q2 coincide con la mediana y representa el 50% de los datos.")
        st.write("Q3 indica el valor por debajo del cual está el 75% de los datos.")
        st.write("Los deciles y percentiles funcionan con la misma lógica, pero con más divisiones.")
        st.write("Estas medidas ayudan a ubicar la posición de un dato dentro del conjunto analizado.")

    st.markdown(f"""
    <div class="tag-box">Modo actual: {modo_analisis}</div>
    """, unsafe_allow_html=True)