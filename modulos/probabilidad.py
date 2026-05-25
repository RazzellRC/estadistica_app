import streamlit as st
import pandas as pd
import numpy as np


def render_muestreo_probabilistico(df_base):
    st.markdown('<div class="section-title">Muestreo probabilístico</div>', unsafe_allow_html=True)

    if df_base is None:
        st.markdown("""
        <div class="card">
        Primero debes cargar un archivo antes de usar este módulo.
        </div>
        """, unsafe_allow_html=True)
        return

    st.markdown("""
    <div class="card-green">
    Este módulo permite aplicar diferentes tipos de muestreo probabilístico sobre los datos cargados.
    El sistema muestra la muestra obtenida y también explica el procedimiento utilizado.
    </div>
    """, unsafe_allow_html=True)

    metodo = st.selectbox(
        "Selecciona el tipo de muestreo",
        [
            "Muestreo Aleatorio Simple",
            "Muestreo Sistemático",
            "Muestreo Estratificado",
            "Muestreo por Conglomerados"
        ]
    )

    tam_muestra = st.number_input("Tamaño de muestra (n)", min_value=1, value=min(10, len(df_base)), step=1)

    if metodo == "Muestreo Aleatorio Simple":
        muestra = df_base.sample(n=min(tam_muestra, len(df_base)), random_state=42)

        st.markdown("### Resultado de la muestra")
        st.dataframe(muestra, use_container_width=True)

        st.markdown("### Cómo se obtuvo")
        st.markdown("""
        <div class="card">
        En el muestreo aleatorio simple todos los elementos de la población tienen la misma probabilidad de ser seleccionados.
        El sistema tomó la base de datos completa y eligió aleatoriamente la cantidad de registros indicada por el usuario.
        </div>
        """, unsafe_allow_html=True)

    elif metodo == "Muestreo Sistemático":
        if tam_muestra >= len(df_base):
            muestra = df_base.copy()
            salto = 1
        else:
            salto = max(len(df_base) // tam_muestra, 1)
            muestra = df_base.iloc[::salto].head(tam_muestra)

        st.markdown("### Resultado de la muestra")
        st.dataframe(muestra, use_container_width=True)

        st.markdown("### Cómo se obtuvo")
        st.markdown(f"""
        <div class="card">
        En el muestreo sistemático se selecciona un elemento cada cierto intervalo fijo.
        El sistema calculó un salto aproximado de <b>{salto}</b> registros y tomó elementos siguiendo ese patrón hasta completar la muestra.
        </div>
        """, unsafe_allow_html=True)

    elif metodo == "Muestreo Estratificado":
        columnas_categoricas = df_base.select_dtypes(exclude="number").columns.tolist()

        if len(columnas_categoricas) == 0:
            st.error("Para usar muestreo estratificado se necesita al menos una columna categórica o de texto.")
            return

        columna_estrato = st.selectbox("Selecciona la columna para formar estratos", columnas_categoricas)

        grupos = df_base.groupby(columna_estrato, group_keys=False)

        try:
            muestra = grupos.apply(
                lambda x: x.sample(
                    n=max(1, round((len(x) / len(df_base)) * tam_muestra)),
                    random_state=42
                )
            ).head(tam_muestra)
        except Exception:
            st.error("No se pudo construir la muestra estratificada con la configuración actual.")
            return

        st.markdown("### Resultado de la muestra")
        st.dataframe(muestra, use_container_width=True)

        st.markdown("### Cómo se obtuvo")
        st.markdown(f"""
        <div class="card">
        En el muestreo estratificado la población se divide en grupos o estratos.
        En este caso se usó la columna <b>{columna_estrato}</b> para formar los estratos.
        Luego se tomó una parte proporcional de cada grupo hasta completar la muestra.
        </div>
        """, unsafe_allow_html=True)

    elif metodo == "Muestreo por Conglomerados":
        columnas_categoricas = df_base.select_dtypes(exclude="number").columns.tolist()

        if len(columnas_categoricas) == 0:
            st.error("Para usar muestreo por conglomerados se necesita al menos una columna categórica o de texto.")
            return

        columna_conglomerado = st.selectbox("Selecciona la columna para formar conglomerados", columnas_categoricas)
        grupos_unicos = df_base[columna_conglomerado].dropna().unique().tolist()

        if len(grupos_unicos) == 0:
            st.error("No hay grupos válidos para trabajar en esa columna.")
            return

        cantidad_conglomerados = st.number_input(
            "Cantidad de conglomerados a seleccionar",
            min_value=1,
            value=1,
            step=1,
            max_value=len(grupos_unicos)
        )

        seleccionados = np.random.RandomState(42).choice(grupos_unicos, size=cantidad_conglomerados, replace=False)
        muestra = df_base[df_base[columna_conglomerado].isin(seleccionados)].head(tam_muestra)

        st.markdown("### Resultado de la muestra")
        st.dataframe(muestra, use_container_width=True)

        st.markdown("### Cómo se obtuvo")
        st.markdown(f"""
        <div class="card">
        En el muestreo por conglomerados la población se divide en grupos naturales.
        En este caso se usó la columna <b>{columna_conglomerado}</b> para formar los conglomerados.
        Luego el sistema seleccionó aleatoriamente los conglomerados elegidos y tomó los registros pertenecientes a ellos.
        </div>
        """, unsafe_allow_html=True)


def render_tipos_variables():
    st.markdown('<div class="section-title">Tipos de variables</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card-green">
    Este módulo ayuda a identificar si una variable es discreta o continua, mostrando la explicación conceptual y el criterio utilizado.
    </div>
    """, unsafe_allow_html=True)

    tipo = st.selectbox(
        "Selecciona el tipo de variable que deseas estudiar",
        ["Variable Discreta", "Variable Continua"]
    )

    if tipo == "Variable Discreta":
        st.markdown("""
        <div class="card">
        <b>Definición:</b> Una variable discreta es aquella cuyos valores se pueden contar y normalmente toman valores enteros.
        <br><br>
        <b>Ejemplos:</b> cantidad de hijos, número de clientes, número que sale en un dado.
        <br><br>
        <b>Cómo se identifica:</b> si los valores no se miden sino que se cuentan, y no tiene sentido usar infinitos decimales, entonces se trata de una variable discreta.
        </div>
        """, unsafe_allow_html=True)

    elif tipo == "Variable Continua":
        st.markdown("""
        <div class="card">
        <b>Definición:</b> Una variable continua es aquella cuyos valores se miden y pueden tomar infinitos valores dentro de un intervalo.
        <br><br>
        <b>Ejemplos:</b> peso, altura, tiempo, temperatura.
        <br><br>
        <b>Cómo se identifica:</b> si los valores no solo se cuentan sino que se miden y pueden expresarse con decimales, entonces se trata de una variable continua.
        </div>
        """, unsafe_allow_html=True)


def render_probabilidad_basica():
    st.markdown('<div class="section-title">Probabilidad básica</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card-green">
    Este módulo calcula la probabilidad básica de un evento a partir de los casos favorables y los casos posibles.
    Además explica la fórmula y el procedimiento.
    </div>
    """, unsafe_allow_html=True)

    casos_favorables = st.number_input("Casos favorables", min_value=0, value=1, step=1)
    casos_posibles = st.number_input("Casos posibles", min_value=1, value=6, step=1)

    probabilidad = casos_favorables / casos_posibles

    st.markdown("### Resultado")
    st.write(f"Probabilidad = {round(probabilidad, 4)}")

    st.markdown("### Cómo se obtuvo")
    st.latex(r"P(A) = \frac{\text{casos favorables}}{\text{casos posibles}}")
    st.markdown(f"""
    <div class="card">
    Se tomó la cantidad de casos favorables igual a <b>{casos_favorables}</b> y la cantidad de casos posibles igual a <b>{casos_posibles}</b>.
    Luego se dividieron ambos valores para obtener la probabilidad del evento.
    </div>
    """, unsafe_allow_html=True)


def render_espacio_muestral():
    st.markdown('<div class="section-title">Espacio muestral</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card-green">
    Este módulo muestra el conjunto de resultados posibles de un experimento aleatorio simple.
    </div>
    """, unsafe_allow_html=True)

    experimento = st.selectbox(
        "Selecciona el experimento",
        ["Lanzar un dado", "Lanzar una moneda", "Lanzar dos monedas"]
    )

    if experimento == "Lanzar un dado":
        espacio = [1, 2, 3, 4, 5, 6]
    elif experimento == "Lanzar una moneda":
        espacio = ["Cara", "Cruz"]
    else:
        espacio = ["Cara-Cara", "Cara-Cruz", "Cruz-Cara", "Cruz-Cruz"]

    st.markdown("### Espacio muestral")
    st.write(espacio)

    st.markdown("### Cómo se obtuvo")
    st.markdown("""
    <div class="card">
    El espacio muestral es el conjunto de todos los resultados posibles de un experimento aleatorio.
    El sistema generó automáticamente los resultados posibles según el experimento seleccionado.
    </div>
    """, unsafe_allow_html=True)


def render_eventos():
    st.markdown('<div class="section-title">Eventos y operaciones con eventos</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card-green">
    Este módulo permite trabajar con unión, intersección y complemento de eventos usando un ejemplo simple con un dado.
    </div>
    """, unsafe_allow_html=True)

    espacio = {1, 2, 3, 4, 5, 6}
    A = {2, 4, 6}
    B = {4, 5, 6}

    operacion = st.selectbox(
        "Selecciona la operación",
        ["Unión (A o B)", "Intersección (A y B)", "Complemento de A"]
    )

    if operacion == "Unión (A o B)":
        resultado = A.union(B)
        explicacion = "La unión reúne todos los elementos que están en A, en B o en ambos."
    elif operacion == "Intersección (A y B)":
        resultado = A.intersection(B)
        explicacion = "La intersección reúne solo los elementos que aparecen al mismo tiempo en A y en B."
    else:
        resultado = espacio.difference(A)
        explicacion = "El complemento de A reúne todos los elementos del espacio muestral que no pertenecen a A."

    st.markdown("### Resultado")
    st.write(f"Espacio muestral: {sorted(espacio)}")
    st.write(f"A = {sorted(A)}")
    st.write(f"B = {sorted(B)}")
    st.write(f"Resultado = {sorted(resultado)}")

    st.markdown("### Cómo se obtuvo")
    st.markdown(f"""
    <div class="card">
    {explicacion}
    En este ejemplo el sistema trabajó con el espacio muestral de un dado, el evento A como números pares y el evento B como números mayores o iguales a 4.
    </div>
    """, unsafe_allow_html=True)