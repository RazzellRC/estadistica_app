import streamlit as st
import pandas as pd

from modulos.estilos import (
    aplicar_estilos,
    mostrar_encabezado,
    mostrar_inicio,
    mostrar_metrica,
    mostrar_tag,
    mostrar_tarjeta_modulo,
    mostrar_sidebar_brand,
    mostrar_sidebar_footer,
)

from modulos.analisis_secundario import (
    render_medidas_especiales,
    render_distribucion_frecuencias,
    render_medidas_posicion
)

from modulos.analisis_final import (
    render_medidas_forma,
    render_graficos,
    render_comparacion_final
)

from modulos.probabilidad import (
    render_muestreo_probabilistico,
    render_tipos_variables,
    render_probabilidad_basica,
    render_espacio_muestral,
    render_eventos
)

from modulos.segundo_momento_ui import (
    render_analisis_textos,
    render_biblioteca_documentos,
    render_interseccion_palabras,
    render_humano_vs_ia,
)

st.set_page_config(
    page_title="Tutor Estadístico Interactivo",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

aplicar_estilos()


def obtener_datos_trabajo(df_base, modo_analisis, tam_muestra):
    if modo_analisis == "Población completa":
        return df_base.copy()
    return df_base.head(tam_muestra).copy()


def obtener_columnas_numericas(df):
    return df.select_dtypes(include="number").columns.tolist()


def calcular_tendencia_central(serie):
    serie = pd.to_numeric(serie, errors="coerce").dropna()
    media = serie.mean()
    mediana = serie.median()
    moda = serie.mode()
    moda_valor = moda.iloc[0] if not moda.empty else "No hay moda"
    return media, mediana, moda_valor, len(serie)


def calcular_dispersion(serie):
    serie = pd.to_numeric(serie, errors="coerce").dropna()
    rango = serie.max() - serie.min()
    varianza = serie.var()
    desviacion = serie.std()
    return rango, varianza, desviacion, len(serie), serie.min(), serie.max()


mostrar_sidebar_brand()

menu = st.sidebar.radio(
    "Selecciona un módulo",
    [
        "Inicio",
        "Carga de datos",
        "Muestreo probabilístico",
        "Tipos de variables",
        "Probabilidad básica",
        "Espacio muestral",
        "Eventos",
        "Tendencia central",
        "Dispersión",
        "Medidas especiales",
        "Distribución de frecuencias",
        "Medidas de posición",
        "Medidas de forma",
        "Gráficos",
        "Comparación final",
        "Análisis de textos",
        "Biblioteca de documentos",
        "Intersección de palabras",
        "Humano vs IA",
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### Archivo de trabajo")

archivo = st.sidebar.file_uploader(
    "Sube un archivo de Excel",
    type=["xlsx", "xls", "xlsm"]
)

df_base = None
nombre_hoja = None

if archivo is not None:
    excel = pd.ExcelFile(archivo)
    hojas = excel.sheet_names
    nombre_hoja = st.sidebar.selectbox("Selecciona la hoja", hojas)
    df_base = excel.parse(nombre_hoja)

st.sidebar.markdown("---")
st.sidebar.markdown("### Tipo de análisis")

modo_analisis = st.sidebar.radio(
    "¿Cómo deseas analizar los datos?",
    ["Población completa", "Muestra automática"]
)

tam_muestra = None
if modo_analisis == "Muestra automática":
    tam_muestra = st.sidebar.number_input(
        "Tamaño de la muestra",
        min_value=1,
        value=200,
        step=1
    )
    st.sidebar.markdown("""
    <div class="small-note">
    El sistema tomará automáticamente los primeros n registros de la hoja seleccionada.
    </div>
    """, unsafe_allow_html=True)

mostrar_sidebar_footer()

if menu != "Inicio":
    mostrar_encabezado()

if menu == "Inicio":
    mostrar_inicio()

elif menu == "Carga de datos":
    st.markdown('<div class="section-title">Carga y preparación de datos</div>', unsafe_allow_html=True)

    if df_base is not None:
        df_trabajo = obtener_datos_trabajo(df_base, modo_analisis, tam_muestra)

        mostrar_tarjeta_modulo(
            "Datos cargados correctamente",
            f"<b>Hoja seleccionada:</b> {nombre_hoja}<br><b>Modo de análisis:</b> {modo_analisis}"
        )

        c1, c2 = st.columns(2)

        with c1:
            mostrar_metrica("Filas analizadas", df_trabajo.shape[0])

        with c2:
            mostrar_metrica("Columnas disponibles", df_trabajo.shape[1])

        st.markdown("### Vista previa de los datos")
        st.dataframe(df_trabajo.head(20), use_container_width=True)
        mostrar_tag(f"Modo actual: {modo_analisis}")

    else:
        mostrar_tarjeta_modulo(
            "Sin archivo cargado",
            "Primero debes subir un archivo de Excel y seleccionar una hoja para comenzar."
        )

elif menu == "Muestreo probabilístico":
    render_muestreo_probabilistico(df_base)

elif menu == "Tipos de variables":
    render_tipos_variables()

elif menu == "Probabilidad básica":
    render_probabilidad_basica()

elif menu == "Espacio muestral":
    render_espacio_muestral()

elif menu == "Eventos":
    render_eventos()

elif menu == "Tendencia central":
    st.markdown('<div class="section-title">Medidas de tendencia central</div>', unsafe_allow_html=True)

    if df_base is not None:
        df_trabajo = obtener_datos_trabajo(df_base, modo_analisis, tam_muestra)
        columnas_numericas = obtener_columnas_numericas(df_trabajo)

        if len(columnas_numericas) >= 2:
            mostrar_tarjeta_modulo(
                "Descripción del módulo",
                "Este módulo calcula la media, la mediana y la moda de dos variables numéricas. "
                "Además muestra los datos utilizados, la fórmula y una explicación del procedimiento."
            )

            col_a = st.selectbox("Selecciona la primera columna numérica", columnas_numericas, key="tc1")
            col_b = st.selectbox("Selecciona la segunda columna numérica", columnas_numericas, key="tc2", index=min(1, len(columnas_numericas)-1))

            serie_a = pd.to_numeric(df_trabajo[col_a], errors="coerce").dropna()
            serie_b = pd.to_numeric(df_trabajo[col_b], errors="coerce").dropna()

            media_a, mediana_a, moda_a, n_a = calcular_tendencia_central(df_trabajo[col_a])
            media_b, mediana_b, moda_b, n_b = calcular_tendencia_central(df_trabajo[col_b])

            resultados_tc = pd.DataFrame({
                "Medida": ["Media", "Mediana", "Moda"],
                col_a: [round(media_a, 4), round(mediana_a, 4), moda_a],
                col_b: [round(media_b, 4), round(mediana_b, 4), moda_b]
            })

            st.markdown("### Resultados")
            st.dataframe(resultados_tc, use_container_width=True)

            st.markdown("### Cómo se obtuvo")
            c1, c2 = st.columns(2)

            with c1:
                mostrar_tarjeta_modulo(
                    "Variable analizada",
                    f"<b>{col_a}</b><br><b>Cantidad de datos:</b> {n_a}<br><b>Modo:</b> {modo_analisis}"
                )
                st.markdown("**Primeros datos utilizados**")
                st.dataframe(serie_a.head(10).reset_index(drop=True), use_container_width=True)
                st.markdown("**Fórmula general de la media**")
                st.latex(r"\bar{x} = \frac{\sum x_i}{n}")
                st.markdown("**Fórmula en Excel**")
                st.code("=PROMEDIO(rango)", language="excel")
                st.write("La media se obtiene sumando todos los valores y dividiendo entre la cantidad de datos.")
                st.markdown("**Fórmula general de la mediana**")
                st.write("Se ordenan los datos y se toma el valor central.")
                st.markdown("**Fórmula en Excel**")
                st.code("=MEDIANA(rango)", language="excel")
                st.markdown("**Fórmula general de la moda**")
                st.write("Es el valor que más se repite.")
                st.markdown("**Fórmula en Excel**")
                st.code("=MODA.UNO(rango)", language="excel")
                st.markdown("**Resultado final**")
                st.write(f"Media: {round(media_a, 4)}")
                st.write(f"Mediana: {round(mediana_a, 4)}")
                st.write(f"Moda: {moda_a}")

            with c2:
                mostrar_tarjeta_modulo(
                    "Variable analizada",
                    f"<b>{col_b}</b><br><b>Cantidad de datos:</b> {n_b}<br><b>Modo:</b> {modo_analisis}"
                )
                st.markdown("**Primeros datos utilizados**")
                st.dataframe(serie_b.head(10).reset_index(drop=True), use_container_width=True)
                st.markdown("**Fórmula general de la media**")
                st.latex(r"\bar{x} = \frac{\sum x_i}{n}")
                st.markdown("**Fórmula en Excel**")
                st.code("=PROMEDIO(rango)", language="excel")
                st.write("La media se obtiene sumando todos los valores y dividiendo entre la cantidad de datos.")
                st.markdown("**Fórmula general de la mediana**")
                st.write("Se ordenan los datos y se toma el valor central.")
                st.markdown("**Fórmula en Excel**")
                st.code("=MEDIANA(rango)", language="excel")
                st.markdown("**Fórmula general de la moda**")
                st.write("Es el valor que más se repite.")
                st.markdown("**Fórmula en Excel**")
                st.code("=MODA.UNO(rango)", language="excel")
                st.markdown("**Resultado final**")
                st.write(f"Media: {round(media_b, 4)}")
                st.write(f"Mediana: {round(mediana_b, 4)}")
                st.write(f"Moda: {moda_b}")

            mostrar_tag(f"Modo actual: {modo_analisis}")
        else:
            st.error("La hoja no contiene al menos dos columnas numéricas. Este módulo solo permite trabajar con datos numéricos.")
    else:
        mostrar_tarjeta_modulo(
            "Sin archivo cargado",
            "Primero debes cargar un archivo antes de usar este módulo."
        )

elif menu == "Dispersión":
    st.markdown('<div class="section-title">Medidas de dispersión</div>', unsafe_allow_html=True)

    if df_base is not None:
        df_trabajo = obtener_datos_trabajo(df_base, modo_analisis, tam_muestra)
        columnas_numericas = obtener_columnas_numericas(df_trabajo)

        if len(columnas_numericas) >= 2:
            mostrar_tarjeta_modulo(
                "Descripción del módulo",
                "Este módulo calcula rango, varianza y desviación estándar de dos variables numéricas, "
                "mostrando además el procedimiento y las fórmulas utilizadas."
            )

            col_a = st.selectbox("Selecciona la primera columna numérica", columnas_numericas, key="disp1")
            col_b = st.selectbox("Selecciona la segunda columna numérica", columnas_numericas, key="disp2", index=min(1, len(columnas_numericas)-1))

            serie_a = pd.to_numeric(df_trabajo[col_a], errors="coerce").dropna()
            serie_b = pd.to_numeric(df_trabajo[col_b], errors="coerce").dropna()

            rango_a, varianza_a, desviacion_a, n_a, min_a, max_a = calcular_dispersion(df_trabajo[col_a])
            rango_b, varianza_b, desviacion_b, n_b, min_b, max_b = calcular_dispersion(df_trabajo[col_b])

            resultados_disp = pd.DataFrame({
                "Medida": ["Rango", "Varianza", "Desviación estándar"],
                col_a: [round(rango_a, 4), round(varianza_a, 4), round(desviacion_a, 4)],
                col_b: [round(rango_b, 4), round(varianza_b, 4), round(desviacion_b, 4)]
            })

            st.markdown("### Resultados")
            st.dataframe(resultados_disp, use_container_width=True)

            st.markdown("### Cómo se obtuvo")
            c1, c2 = st.columns(2)

            with c1:
                mostrar_tarjeta_modulo(
                    "Variable analizada",
                    f"<b>{col_a}</b><br><b>Cantidad de datos:</b> {n_a}<br><b>Valor mínimo:</b> {round(min_a,4)}<br><b>Valor máximo:</b> {round(max_a,4)}"
                )
                st.markdown("**Primeros datos utilizados**")
                st.dataframe(serie_a.head(10).reset_index(drop=True), use_container_width=True)
                st.markdown("**Fórmula general del rango**")
                st.latex(r"R = x_{max} - x_{min}")
                st.markdown("**Fórmula en Excel**")
                st.code("=MAX(rango)-MIN(rango)", language="excel")
                st.markdown("**Fórmula general de la varianza**")
                st.latex(r"s^2 = \frac{\sum (x_i - \bar{x})^2}{n-1}")
                st.markdown("**Fórmula en Excel**")
                st.code("=VAR.S(rango)", language="excel")
                st.markdown("**Fórmula general de la desviación estándar**")
                st.latex(r"s = \sqrt{s^2}")
                st.markdown("**Fórmula en Excel**")
                st.code("=DESVEST.M(rango)", language="excel")
                st.markdown("**Resultado final**")
                st.write(f"Rango: {round(rango_a, 4)}")
                st.write(f"Varianza: {round(varianza_a, 4)}")
                st.write(f"Desviación estándar: {round(desviacion_a, 4)}")

            with c2:
                mostrar_tarjeta_modulo(
                    "Variable analizada",
                    f"<b>{col_b}</b><br><b>Cantidad de datos:</b> {n_b}<br><b>Valor mínimo:</b> {round(min_b,4)}<br><b>Valor máximo:</b> {round(max_b,4)}"
                )
                st.markdown("**Primeros datos utilizados**")
                st.dataframe(serie_b.head(10).reset_index(drop=True), use_container_width=True)
                st.markdown("**Fórmula general del rango**")
                st.latex(r"R = x_{max} - x_{min}")
                st.markdown("**Fórmula en Excel**")
                st.code("=MAX(rango)-MIN(rango)", language="excel")
                st.markdown("**Fórmula general de la varianza**")
                st.latex(r"s^2 = \frac{\sum (x_i - \bar{x})^2}{n-1}")
                st.markdown("**Fórmula en Excel**")
                st.code("=VAR.S(rango)", language="excel")
                st.markdown("**Fórmula general de la desviación estándar**")
                st.latex(r"s = \sqrt{s^2}")
                st.markdown("**Fórmula en Excel**")
                st.code("=DESVEST.M(rango)", language="excel")
                st.markdown("**Resultado final**")
                st.write(f"Rango: {round(rango_b, 4)}")
                st.write(f"Varianza: {round(varianza_b, 4)}")
                st.write(f"Desviación estándar: {round(desviacion_b, 4)}")

            mostrar_tag(f"Modo actual: {modo_analisis}")
        else:
            st.error("La hoja no contiene al menos dos columnas numéricas. Este módulo solo permite trabajar con datos numéricos.")
    else:
        mostrar_tarjeta_modulo(
            "Sin archivo cargado",
            "Primero debes cargar un archivo antes de usar este módulo."
        )

elif menu == "Medidas especiales":
    render_medidas_especiales(df_base, modo_analisis, tam_muestra, obtener_datos_trabajo, obtener_columnas_numericas)

elif menu == "Distribución de frecuencias":
    render_distribucion_frecuencias(df_base, modo_analisis, tam_muestra, obtener_datos_trabajo, obtener_columnas_numericas)

elif menu == "Medidas de posición":
    render_medidas_posicion(df_base, modo_analisis, tam_muestra, obtener_datos_trabajo, obtener_columnas_numericas)

elif menu == "Medidas de forma":
    render_medidas_forma(df_base, modo_analisis, tam_muestra, obtener_datos_trabajo, obtener_columnas_numericas)

elif menu == "Gráficos":
    render_graficos(df_base, modo_analisis, tam_muestra, obtener_datos_trabajo, obtener_columnas_numericas)

elif menu == "Comparación final":
    render_comparacion_final(df_base, modo_analisis, tam_muestra, obtener_columnas_numericas)

elif menu == "Análisis de textos":
    render_analisis_textos()

elif menu == "Biblioteca de documentos":
    render_biblioteca_documentos()

elif menu == "Intersección de palabras":
    render_interseccion_palabras()

elif menu == "Humano vs IA":
    render_humano_vs_ia()