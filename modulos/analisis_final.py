import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px


def render_medidas_forma(df_base, modo_analisis, tam_muestra, obtener_datos_trabajo, obtener_columnas_numericas):
    st.markdown('<div class="section-title">Medidas de forma</div>', unsafe_allow_html=True)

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
    Este módulo calcula asimetría y curtosis para describir la forma de la distribución de una variable numérica.
    Además de mostrar el resultado, explica qué representa cada medida, qué idea matemática utiliza y cómo se interpreta.
    </div>
    """, unsafe_allow_html=True)

    columna = st.selectbox("Selecciona la columna numérica", columnas_numericas, key="forma_col")
    serie = pd.to_numeric(df_trabajo[columna], errors="coerce").dropna()

    asimetria = serie.skew()
    curtosis = serie.kurt()
    media = serie.mean()
    desviacion = serie.std()

    resultados = pd.DataFrame({
        "Medida": ["Asimetría", "Curtosis"],
        "Valor": [round(asimetria, 4), round(curtosis, 4)]
    })

    st.markdown("### Resultados")
    st.dataframe(resultados, use_container_width=True)

    if asimetria > 0:
        interpretacion_asimetria = "La asimetría es positiva, por lo que la distribución presenta una cola más extendida hacia la derecha."
    elif asimetria < 0:
        interpretacion_asimetria = "La asimetría es negativa, por lo que la distribución presenta una cola más extendida hacia la izquierda."
    else:
        interpretacion_asimetria = "La asimetría es cercana a cero, por lo que la distribución es aproximadamente simétrica."

    if curtosis > 0:
        interpretacion_curtosis = "La curtosis es positiva, lo que indica una distribución más apuntada o concentrada que una normal."
    elif curtosis < 0:
        interpretacion_curtosis = "La curtosis es negativa, lo que indica una distribución más achatada o menos concentrada que una normal."
    else:
        interpretacion_curtosis = "La curtosis es cercana a cero, por lo que la forma se aproxima a una distribución normal."

    st.markdown("### Cómo se obtuvo")
    c1, c2 = st.columns(2)

    with c1:
        st.markdown(f"""
        <div class="card">
        <b>Variable analizada:</b> {columna}<br>
        <b>Cantidad de datos utilizados:</b> {len(serie)}<br>
        <b>Media de apoyo:</b> {round(media, 4)}<br>
        <b>Desviación estándar de apoyo:</b> {round(desviacion, 4)}<br>
        <b>Modo de análisis:</b> {modo_analisis}
        </div>
        """, unsafe_allow_html=True)

        st.markdown("**Primeros datos utilizados**")
        st.dataframe(serie.head(10).reset_index(drop=True), use_container_width=True)

        st.markdown("**Asimetría**")
        st.write("La asimetría mide hacia qué lado se inclina la distribución de los datos con respecto a su centro.")
        st.latex(r"As = \frac{1}{n}\sum \left(\frac{x_i - \bar{x}}{s}\right)^3")
        st.code("=COEFICIENTE.ASIMETRIA(rango)", language="excel")
        st.write("Matemáticamente se basa en las desviaciones de los datos respecto a la media, elevadas al cubo y estandarizadas con la desviación estándar.")

        st.markdown("**Curtosis**")
        st.write("La curtosis mide qué tan apuntada o achatada es la distribución en comparación con una distribución normal.")
        st.latex(r"K = \frac{1}{n}\sum \left(\frac{x_i - \bar{x}}{s}\right)^4 - 3")
        st.code("=CURTOSIS(rango)", language="excel")
        st.write("Matemáticamente se basa en las desviaciones respecto a la media, elevadas a la cuarta potencia, lo que da más peso a valores extremos.")

    with c2:
        st.markdown("**Interpretación del resultado**")
        st.write(f"Asimetría: {round(asimetria, 4)}")
        st.write(interpretacion_asimetria)
        st.write("")
        st.write(f"Curtosis: {round(curtosis, 4)}")
        st.write(interpretacion_curtosis)

        st.markdown("**Cómo se ocupó en el sistema**")
        st.write("Primero se tomaron solo los datos numéricos válidos de la columna seleccionada.")
        st.write("Después se calculó la media y la desviación estándar como valores de apoyo.")
        st.write("Luego se aplicaron las expresiones estadísticas de asimetría y curtosis sobre la distribución completa.")
        st.write("Finalmente el sistema mostró el coeficiente obtenido y una interpretación textual del comportamiento de la variable.")

    st.markdown(f"""
    <div class="tag-box">Modo actual: {modo_analisis}</div>
    """, unsafe_allow_html=True)


def render_graficos(df_base, modo_analisis, tam_muestra, obtener_datos_trabajo, obtener_columnas_numericas):
    st.markdown('<div class="section-title">Gráficos</div>', unsafe_allow_html=True)

    if df_base is None:
        st.markdown("""
        <div class="card">
        Primero debes cargar un archivo antes de usar este módulo.
        </div>
        """, unsafe_allow_html=True)
        return

    df_trabajo = obtener_datos_trabajo(df_base, modo_analisis, tam_muestra)
    columnas_numericas = obtener_columnas_numericas(df_trabajo)
    columnas_totales = df_trabajo.columns.tolist()

    if len(columnas_totales) == 0:
        st.error("No hay columnas disponibles para graficar.")
        return

    st.markdown("""
    <div class="card-green">
    Este módulo permite generar gráficos a partir de la columna que el usuario seleccione.
    Si el gráfico requiere agrupación, el sistema construye automáticamente los intervalos y frecuencias necesarios.
    </div>
    """, unsafe_allow_html=True)

    tipo_grafico = st.selectbox(
        "Selecciona el tipo de gráfico",
        ["Histograma", "Barras", "Polígono de frecuencias", "Líneas", "Pastel"]
    )

    if tipo_grafico in ["Histograma", "Polígono de frecuencias", "Líneas"]:
        if len(columnas_numericas) == 0:
            st.error("Este tipo de gráfico requiere una columna numérica.")
            return

        columna = st.selectbox("Selecciona la columna numérica", columnas_numericas, key="graf_num")
        serie = pd.to_numeric(df_trabajo[columna], errors="coerce").dropna()

        if tipo_grafico == "Histograma":
            bins = st.number_input("Cantidad de intervalos", min_value=2, value=10, step=1)
            fig = px.histogram(x=serie, nbins=int(bins), title=f"Histograma de {columna}")
            st.plotly_chart(fig, use_container_width=True)

            st.markdown("### Cómo se obtuvo")
            st.write("Se tomó la columna numérica elegida por el usuario.")
            st.write("Luego el sistema agrupó automáticamente los valores en intervalos.")
            st.write("Después contó cuántos datos cayeron en cada intervalo.")
            st.write("Con esa agrupación se generó el histograma.")
            st.code("Base conceptual: distribución de frecuencias agrupada en intervalos", language="text")

        elif tipo_grafico == "Polígono de frecuencias":
            clases = st.number_input("Cantidad de clases", min_value=2, value=10, step=1, key="poly_clases")
            minimo = serie.min()
            maximo = serie.max()
            bins = np.linspace(minimo, maximo, int(clases) + 1)
            categorias = pd.cut(serie, bins=bins, include_lowest=True)
            frecuencia = categorias.value_counts().sort_index()
            marcas = [(interval.left + interval.right) / 2 for interval in frecuencia.index]

            df_poly = pd.DataFrame({
                "Marca de clase": marcas,
                "Frecuencia": frecuencia.values
            })

            fig = px.line(df_poly, x="Marca de clase", y="Frecuencia", markers=True, title=f"Polígono de frecuencias de {columna}")
            st.plotly_chart(fig, use_container_width=True)

            st.markdown("### Cómo se obtuvo")
            st.write("Primero se agruparon los datos en clases o intervalos.")
            st.write("Luego se calculó la frecuencia de cada clase.")
            st.write("Después se determinó la marca de clase, que es el punto medio de cada intervalo.")
            st.write("Finalmente se unieron esas marcas de clase mediante líneas para formar el polígono de frecuencias.")

        elif tipo_grafico == "Líneas":
            df_linea = pd.DataFrame({
                "Índice": range(1, len(serie) + 1),
                "Valor": serie.values
            })

            fig = px.line(df_linea, x="Índice", y="Valor", title=f"Gráfico de líneas de {columna}")
            st.plotly_chart(fig, use_container_width=True)

            st.markdown("### Cómo se obtuvo")
            st.write("Se tomaron los valores en el orden en que aparecen dentro de la tabla.")
            st.write("Luego se representó cada valor sobre un eje y se unieron mediante una línea continua.")
            st.write("Este gráfico sirve para ver cambios o comportamiento secuencial de los datos.")

    elif tipo_grafico == "Barras":
        columna = st.selectbox("Selecciona la columna", columnas_totales, key="graf_barra")
        conteo = df_trabajo[columna].astype(str).value_counts().reset_index()
        conteo.columns = [columna, "Frecuencia"]

        fig = px.bar(conteo, x=columna, y="Frecuencia", title=f"Gráfico de barras de {columna}")
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Cómo se obtuvo")
        st.write("Se contó cuántas veces aparece cada valor o categoría de la columna seleccionada.")
        st.write("Después esas frecuencias se representaron mediante barras.")
        st.write("Este gráfico permite comparar cantidades entre categorías.")

    elif tipo_grafico == "Pastel":
        columna = st.selectbox("Selecciona la columna", columnas_totales, key="graf_pastel")
        conteo = df_trabajo[columna].astype(str).value_counts().reset_index()
        conteo.columns = [columna, "Frecuencia"]

        fig = px.pie(conteo, names=columna, values="Frecuencia", title=f"Gráfico de pastel de {columna}")
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Cómo se obtuvo")
        st.write("Se calculó la frecuencia de cada categoría en la columna seleccionada.")
        st.write("Luego cada frecuencia se convirtió en una porción del total.")
        st.write("El gráfico de pastel permite ver la proporción relativa de cada categoría.")

    st.markdown(f"""
    <div class="tag-box">Modo actual: {modo_analisis}</div>
    """, unsafe_allow_html=True)


def render_comparacion_final(df_base, modo_analisis, tam_muestra, obtener_columnas_numericas):
    st.markdown('<div class="section-title">Comparación final</div>', unsafe_allow_html=True)

    if df_base is None:
        st.markdown("""
        <div class="card">
        Primero debes cargar un archivo antes de usar este módulo.
        </div>
        """, unsafe_allow_html=True)
        return

    columnas_numericas = obtener_columnas_numericas(df_base)

    if len(columnas_numericas) == 0:
        st.error("La hoja no contiene columnas numéricas para comparar.")
        return

    st.markdown("""
    <div class="card-green">
    Este módulo compara una muestra automática frente a la población completa para analizar qué tan cercana es en comportamiento.
    La comparación se basa principalmente en la media y la desviación estándar.
    </div>
    """, unsafe_allow_html=True)

    columna = st.selectbox("Selecciona la columna numérica a comparar", columnas_numericas, key="comp_col")
    tam = st.number_input("Tamaño de la muestra para comparar", min_value=1, value=200, step=1, key="comp_n")

    serie_poblacion = pd.to_numeric(df_base[columna], errors="coerce").dropna()
    serie_muestra = serie_poblacion.head(tam)

    media_p = serie_poblacion.mean()
    desv_p = serie_poblacion.std()

    media_m = serie_muestra.mean()
    desv_m = serie_muestra.std()

    diferencia_media = abs(media_p - media_m)
    diferencia_desv = abs(desv_p - desv_m)

    resultados = pd.DataFrame({
        "Grupo": ["Población completa", "Muestra automática"],
        "Cantidad de datos": [len(serie_poblacion), len(serie_muestra)],
        "Media": [round(media_p, 4), round(media_m, 4)],
        "Desviación estándar": [round(desv_p, 4), round(desv_m, 4)]
    })

    st.markdown("### Resultados")
    st.dataframe(resultados, use_container_width=True)

    if diferencia_media < 1 and diferencia_desv < 1:
        conclusion = "La muestra es muy cercana a la población, porque tanto su media como su desviación estándar presentan diferencias pequeñas."
    elif diferencia_media < 5 and diferencia_desv < 5:
        conclusion = "La muestra representa de forma aceptable a la población, aunque ya se observan algunas diferencias moderadas."
    else:
        conclusion = "La muestra presenta diferencias más notorias respecto a la población, por lo que no representa de forma tan cercana su comportamiento general."

    st.markdown("### Cómo se obtuvo")
    c1, c2 = st.columns(2)

    with c1:
        st.markdown(f"""
        <div class="card">
        <b>Variable analizada:</b> {columna}<br>
        <b>Cantidad de datos en la población:</b> {len(serie_poblacion)}<br>
        <b>Cantidad de datos en la muestra:</b> {len(serie_muestra)}
        </div>
        """, unsafe_allow_html=True)

        st.write("Primero se tomó toda la columna como población completa.")
        st.write("Después se extrajo una muestra automática con el tamaño indicado por el usuario.")
        st.write("Luego se calcularon dos medidas para ambos grupos: la media y la desviación estándar.")
        st.write("La media se usó para comparar el centro o promedio de los datos.")
        st.write("La desviación estándar se usó para comparar la dispersión o variabilidad de los datos.")

        st.markdown("**Fórmulas en Excel relacionadas**")
        st.code("=PROMEDIO(rango)", language="excel")
        st.code("=DESVEST.M(rango)", language="excel")

    with c2:
        st.markdown("**Diferencias observadas**")
        st.write(f"Diferencia de medias: {round(diferencia_media, 4)}")
        st.write(f"Diferencia de desviación estándar: {round(diferencia_desv, 4)}")

        st.markdown("**Interpretación**")
        st.write("Si la media de la muestra está cerca de la media de la población, entonces el promedio de ambas es parecido.")
        st.write("Si la desviación estándar de la muestra está cerca de la de la población, entonces la variabilidad también es parecida.")
        st.write("Cuando ambas diferencias son pequeñas, se considera que la muestra representa mejor a la población.")

        st.markdown("**Conclusión final**")
        st.write(conclusion)

    st.markdown(f"""
    <div class="tag-box">Comparación realizada sobre: {columna}</div>
    """, unsafe_allow_html=True)