"""
Interfaz Streamlit del Segundo Momento (análisis textual).
"""

from __future__ import annotations

from collections import Counter

import pandas as pd
import streamlit as st

from modulos.estilos import mostrar_metrica, mostrar_tag, mostrar_tarjeta_modulo
from modulos.segundo_momento_logica import (
    BibliotecaTextos,
    DocumentoTexto,
    FuenteDocumento,
    PalabraFrecuencia,
    intersectar_palabras,
    palabras_mas_comunes,
)

FUENTES_OPCIONES = [f.value for f in FuenteDocumento]
FUENTES_IA = (
    FuenteDocumento.CHATGPT,
    FuenteDocumento.GEMINI,
    FuenteDocumento.CLAUDE,
)
TOP_TABLA = 15
TOP_INTERSECCION = 50


def _inicializar_biblioteca() -> BibliotecaTextos:
    if "biblioteca_textos" not in st.session_state:
        st.session_state.biblioteca_textos = BibliotecaTextos()
    return st.session_state.biblioteca_textos


def _es_fuente_ia(fuente: FuenteDocumento) -> bool:
    return fuente in FUENTES_IA


def _tabla_ranking(palabras: list[PalabraFrecuencia]) -> pd.DataFrame:
    if not palabras:
        return pd.DataFrame(columns=["#", "Palabra", "Frecuencia (f)", "Probabilidad (P)", "%"])
    filas = []
    for i, item in enumerate(palabras, start=1):
        filas.append({
            "#": i,
            "Palabra": item.palabra,
            "Frecuencia (f)": item.frecuencia,
            "Probabilidad (P)": item.probabilidad,
            "%": f"{item.probabilidad * 100:.2f}%",
        })
    return pd.DataFrame(filas)


def _resumen_top(palabras: list[PalabraFrecuencia], maximo: int = 5) -> str:
    if not palabras:
        return "—"
    return ", ".join(f"{p.palabra} ({p.frecuencia})" for p in palabras[:maximo])


def _fusionar_frecuencias(documentos: list[DocumentoTexto]) -> dict[str, int]:
    contador: Counter[str] = Counter()
    for doc in documentos:
        contador.update(doc.frecuencias)
    return dict(contador)


def _vocabulario_top(frecuencias: dict[str, int], top_n: int = TOP_INTERSECCION) -> set[str]:
    total = sum(frecuencias.values())
    if total == 0:
        return set()
    ranking = palabras_mas_comunes(frecuencias, n=top_n, total=total)
    return {p.palabra for p in ranking}


def _interseccion_grupos(
    frecuencias_a: dict[str, int],
    frecuencias_b: dict[str, int],
    *,
    top_n: int = TOP_INTERSECCION,
) -> list[dict]:
    comunes = _vocabulario_top(frecuencias_a, top_n) & _vocabulario_top(frecuencias_b, top_n)
    filas = []
    for palabra in sorted(comunes):
        fa = frecuencias_a.get(palabra, frecuencias_a.get(palabra.lower(), 0))
        fb = frecuencias_b.get(palabra, frecuencias_b.get(palabra.lower(), 0))
        total_a = sum(frecuencias_a.values()) or 1
        total_b = sum(frecuencias_b.values()) or 1
        filas.append({
            "Palabra": palabra,
            "Freq. grupo A": fa,
            "P(A)": round(fa / total_a, 6),
            "Freq. grupo B": fb,
            "P(B)": round(fb / total_b, 6),
        })
    filas.sort(key=lambda r: r["P(A)"] + r["P(B)"], reverse=True)
    return filas


def render_analisis_textos() -> None:
    st.markdown('<div class="section-title">Análisis de textos</div>', unsafe_allow_html=True)

    biblioteca = _inicializar_biblioteca()

    st.markdown("""
    <div class="card-green">
    Ingresa un fragmento o documento, indica su fuente de origen y añádelo a la biblioteca.
    El sistema limpiará el texto, filtrará palabras vacías y calculará frecuencias y probabilidades.
    </div>
    """, unsafe_allow_html=True)

    mostrar_tarjeta_modulo(
        "Procedimiento",
        "1. Escribe o pega el texto.<br>"
        "2. Asigna un nombre y selecciona la fuente (Humano, ChatGPT, Gemini o Claude).<br>"
        "3. Pulsa <b>Añadir a la biblioteca</b> para procesarlo y guardarlo."
    )

    with st.form("form_analisis_texto", clear_on_submit=False):
        c1, c2 = st.columns(2)
        with c1:
            nombre = st.text_input(
                "Nombre del documento",
                placeholder="Ej: Fragmento 1 — Crónica",
            )
        with c2:
            fuente = st.selectbox("Fuente", FUENTES_OPCIONES)

        texto = st.text_area(
            "Contenido del texto",
            height=220,
            placeholder="Pega aquí el texto a analizar…",
        )

        enviar = st.form_submit_button("Añadir a la biblioteca", type="primary")

    if enviar:
        if not texto or len(texto.strip()) < 10:
            st.error("El texto es demasiado corto. Ingresa al menos 10 caracteres.")
        else:
            nombre_final = nombre.strip() if nombre.strip() else f"Documento {len(biblioteca.documentos) + 1}"
            try:
                doc = biblioteca.agregar(nombre_final, fuente, texto, top_n=TOP_INTERSECCION)
                st.session_state["ultimo_documento_id"] = doc.id
                st.success(f'"{nombre_final}" se añadió correctamente a la biblioteca.')
            except ValueError as exc:
                st.error(str(exc))

    ultimo_id = st.session_state.get("ultimo_documento_id")
    if ultimo_id:
        doc = biblioteca.obtener(ultimo_id)
        if doc is not None:
            st.markdown("### Último documento procesado")
            c1, c2, c3 = st.columns(3)
            with c1:
                mostrar_metrica("Total de palabras", doc.total_palabras)
            with c2:
                mostrar_metrica("Fuente", doc.fuente.value)
            with c3:
                mostrar_metrica("Documentos en biblioteca", len(biblioteca.documentos))

            top15 = palabras_mas_comunes(
                doc.frecuencias,
                n=TOP_TABLA,
                total=doc.total_palabras,
            )
            st.markdown("### Top 15 palabras más frecuentes")
            st.dataframe(_tabla_ranking(top15), use_container_width=True, hide_index=True)

            st.markdown(f"""
            <div class="formula-box">
            <b>Fórmula:</b> P(palabra) = f / N &nbsp;|&nbsp;
            N = {doc.total_palabras} palabras procesadas
            </div>
            """, unsafe_allow_html=True)

    mostrar_tag(f"Documentos en biblioteca: {len(biblioteca.documentos)}")


def render_biblioteca_documentos() -> None:
    st.markdown('<div class="section-title">Biblioteca de documentos</div>', unsafe_allow_html=True)

    biblioteca = _inicializar_biblioteca()

    st.markdown("""
    <div class="card-green">
    Consulta los textos guardados, revisa su resumen de frecuencias y elimina entradas que ya no necesites.
    </div>
    """, unsafe_allow_html=True)

    if biblioteca.vacia():
        st.markdown("""
        <div class="card">
        La biblioteca está vacía. Ve a <b>Análisis de textos</b> para cargar el primer documento.
        </div>
        """, unsafe_allow_html=True)
        return

    resumen = pd.DataFrame([
        {
            "Nombre": doc.nombre,
            "Fuente": doc.fuente.value,
            "Total palabras": doc.total_palabras,
            "Top palabras": _resumen_top(doc.top_palabras, maximo=5),
        }
        for doc in biblioteca.documentos
    ])
    st.markdown("### Resumen general")
    st.dataframe(resumen, use_container_width=True, hide_index=True)

    st.markdown("### Detalle por documento")
    for doc in biblioteca.documentos:
        with st.expander(f"{doc.nombre} — {doc.fuente.value}", expanded=False):
            c1, c2 = st.columns([3, 1])
            with c1:
                mostrar_tarjeta_modulo(
                    "Información",
                    f"<b>Fuente:</b> {doc.fuente.value}<br>"
                    f"<b>Total de palabras:</b> {doc.total_palabras}<br>"
                    f"<b>Palabras distintas:</b> {len(doc.frecuencias)}"
                )
            with c2:
                if st.button("Eliminar", key=f"eliminar_doc_{doc.id}", type="secondary"):
                    biblioteca.eliminar(doc.id)
                    if st.session_state.get("ultimo_documento_id") == doc.id:
                        st.session_state.pop("ultimo_documento_id", None)
                    st.rerun()

            top15 = palabras_mas_comunes(
                doc.frecuencias,
                n=TOP_TABLA,
                total=doc.total_palabras,
            )
            st.dataframe(_tabla_ranking(top15), use_container_width=True, hide_index=True)

    mostrar_tag(f"Total: {len(biblioteca.documentos)} documento(s)")


def render_interseccion_palabras() -> None:
    st.markdown('<div class="section-title">Intersección de palabras</div>', unsafe_allow_html=True)

    biblioteca = _inicializar_biblioteca()

    st.markdown("""
    <div class="card-green">
    Identifica las palabras que aparecen en el ranking de <b>todos</b> los documentos de la biblioteca.
    Son candidatas útiles para comparar estilos o preparar análisis bayesianos posteriores.
    </div>
    """, unsafe_allow_html=True)

    if len(biblioteca.documentos) < 2:
        st.markdown("""
        <div class="card">
        Necesitas al menos <b>2 documentos</b> en la biblioteca para calcular la intersección.
        </div>
        """, unsafe_allow_html=True)
        return

    top_n = st.slider(
        "Profundidad del ranking por documento",
        min_value=15,
        max_value=50,
        value=TOP_INTERSECCION,
        step=5,
        help="Se comparan las palabras más frecuentes de cada documento (como en el Top 50 de Tejerina).",
    )

    if st.button("Calcular intersección", type="primary"):
        try:
            resultado = intersectar_palabras(biblioteca.documentos, top_n=top_n)
            st.session_state["ultima_interseccion"] = resultado
        except ValueError as exc:
            st.error(str(exc))

    resultado = st.session_state.get("ultima_interseccion")
    if resultado is None:
        return

    mostrar_tarjeta_modulo(
        "Resultado",
        f"Se analizaron <b>{resultado.total_documentos}</b> documentos.<br>"
        f"Se encontraron <b>{len(resultado.palabras)}</b> palabra(s) en común "
        f"(ranking top {resultado.top_n_consultado} por documento)."
    )

    nombres_docs = [doc.nombre for doc in biblioteca.documentos]
    filas = []
    for item in resultado.detalle:
        fila = {
            "Palabra": item.palabra,
            "Freq. promedio": item.freq_promedio,
            "Prob. promedio": item.prob_promedio,
        }
        for nombre in nombres_docs:
            fila[f"Freq. «{nombre}»"] = item.frecuencias_por_documento.get(nombre, 0)
        filas.append(fila)

    st.markdown("### Palabras compartidas por todos los documentos")
    st.dataframe(pd.DataFrame(filas), use_container_width=True, hide_index=True)

    st.markdown(f"""
    <div class="formula-box">
    <b>Fórmula:</b> C = D₁ ∩ D₂ ∩ … ∩ Dₙ
    </div>
    """, unsafe_allow_html=True)


def render_humano_vs_ia() -> None:
    st.markdown('<div class="section-title">Humano vs IA</div>', unsafe_allow_html=True)

    biblioteca = _inicializar_biblioteca()

    st.markdown("""
    <div class="card-green">
    Compara el vocabulario de textos humanos frente a textos generados por IA
    (ChatGPT, Gemini o Claude). Se muestran los top 15 por grupo y las palabras que se repiten.
    </div>
    """, unsafe_allow_html=True)

    docs_humano = biblioteca.listar_por_fuente(FuenteDocumento.HUMANO)
    docs_ia = [d for d in biblioteca.documentos if _es_fuente_ia(d.fuente)]

    c1, c2 = st.columns(2)
    with c1:
        mostrar_metrica("Documentos humanos", len(docs_humano))
    with c2:
        mostrar_metrica("Documentos IA", len(docs_ia))

    if not docs_humano:
        st.warning("No hay documentos con fuente «Humano» en la biblioteca.")
    if not docs_ia:
        st.warning("No hay documentos de IA (ChatGPT, Gemini o Claude) en la biblioteca.")

    if not docs_humano or not docs_ia:
        st.markdown("""
        <div class="card">
        Carga al menos un documento <b>Humano</b> y uno de <b>IA</b> para activar la comparación.
        </div>
        """, unsafe_allow_html=True)
        return

    freq_humano = _fusionar_frecuencias(docs_humano)
    freq_ia = _fusionar_frecuencias(docs_ia)
    total_h = sum(freq_humano.values())
    total_ia = sum(freq_ia.values())

    top_humano = palabras_mas_comunes(freq_humano, n=TOP_TABLA, total=total_h)
    top_ia = palabras_mas_comunes(freq_ia, n=TOP_TABLA, total=total_ia)

    st.markdown("### Top 15 por grupo")
    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("#### Textos humanos (agrupados)")
        st.dataframe(_tabla_ranking(top_humano), use_container_width=True, hide_index=True)
    with col_b:
        st.markdown("#### Textos IA (agrupados)")
        st.dataframe(_tabla_ranking(top_ia), use_container_width=True, hide_index=True)

    fuentes_ia_con_datos = [f for f in FUENTES_IA if biblioteca.listar_por_fuente(f)]
    if fuentes_ia_con_datos:
        st.markdown("### Top 15 por fuente de IA")
        for fuente in fuentes_ia_con_datos:
            docs_fuente = biblioteca.listar_por_fuente(fuente)
            freq = _fusionar_frecuencias(docs_fuente)
            total = sum(freq.values())
            top = palabras_mas_comunes(freq, n=TOP_TABLA, total=total)
            with st.expander(fuente.value, expanded=False):
                st.dataframe(_tabla_ranking(top), use_container_width=True, hide_index=True)

    repetidas = _interseccion_grupos(freq_humano, freq_ia, top_n=TOP_INTERSECCION)
    st.markdown("### Palabras que se repiten entre Humano e IA")
    if not repetidas:
        st.info(
            f"No se encontraron coincidencias en el top {TOP_INTERSECCION} "
            "de cada grupo. Prueba con más documentos o textos más largos."
        )
    else:
        mostrar_tarjeta_modulo(
            "Interpretación",
            f"Se detectaron <b>{len(repetidas)}</b> término(s) presentes en el ranking "
            f"de ambos grupos (humano e IA)."
        )
        df_rep = pd.DataFrame(repetidas)
        df_rep["% Humano"] = (df_rep["P(A)"] * 100).round(2).astype(str) + "%"
        df_rep["% IA"] = (df_rep["P(B)"] * 100).round(2).astype(str) + "%"
        columnas = ["Palabra", "Freq. grupo A", "% Humano", "Freq. grupo B", "% IA"]
        st.dataframe(df_rep[columnas], use_container_width=True, hide_index=True)

    mostrar_tag(
        f"Comparación: {len(docs_humano)} humano(s) vs {len(docs_ia)} documento(s) IA"
    )
