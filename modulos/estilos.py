import streamlit as st


def aplicar_estilos():
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

        :root {
            --bg-main: #F8F7FF;
            --sidebar-bg: #241042;
            --primary: #7C3AED;
            --primary-light: #A78BFA;
            --primary-soft: #EDE9FE;
            --card-bg: #FFFFFF;
            --text-strong: #1F2937;
            --text-soft: #6B7280;
            --border-soft: #E5E7EB;
            --shadow-sm: 0 1px 3px rgba(36, 16, 66, 0.06);
            --shadow-md: 0 4px 16px rgba(36, 16, 66, 0.08);
            --shadow-lg: 0 8px 30px rgba(36, 16, 66, 0.10);
        }

        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif !important;
        }

        .stApp {
            background: var(--bg-main) !important;
        }

        [data-testid="stAppViewContainer"] {
            background: var(--bg-main) !important;
        }

        [data-testid="stHeader"] {
            background: transparent !important;
        }

        .block-container {
            padding-top: 1.5rem !important;
            max-width: 1200px !important;
        }

        /* ── Sidebar ── */
        section[data-testid="stSidebar"] {
            background: var(--sidebar-bg) !important;
            border-right: none !important;
            box-shadow: 4px 0 24px rgba(36, 16, 66, 0.15);
        }

        section[data-testid="stSidebar"] > div {
            background: var(--sidebar-bg) !important;
        }

        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3,
        section[data-testid="stSidebar"] label,
        section[data-testid="stSidebar"] p,
        section[data-testid="stSidebar"] span,
        section[data-testid="stSidebar"] .stMarkdown {
            color: #F3F0FF !important;
        }

        section[data-testid="stSidebar"] hr {
            border-color: rgba(167, 139, 250, 0.25) !important;
            margin: 1rem 0 !important;
        }

        section[data-testid="stSidebar"] .sidebar-brand-title {
            color: #FFFFFF !important;
            font-size: 1.05rem !important;
            font-weight: 800 !important;
            line-height: 1.3 !important;
            margin: 0 !important;
        }

        section[data-testid="stSidebar"] .sidebar-brand-sub {
            color: #A78BFA !important;
            font-size: 0.72rem !important;
            font-weight: 600 !important;
            letter-spacing: 0.08em !important;
            text-transform: uppercase !important;
        }

        section[data-testid="stSidebar"] .sidebar-footer {
            background: rgba(255,255,255,0.06) !important;
            border: 1px solid rgba(167,139,250,0.2) !important;
            border-radius: 14px !important;
            padding: 12px 14px !important;
            margin-top: 1rem !important;
        }

        section[data-testid="stSidebar"] .sidebar-footer p {
            color: #C4B5FD !important;
            font-size: 0.78rem !important;
            line-height: 1.45 !important;
            margin: 0 !important;
        }

        /* Radio menú sidebar */
        section[data-testid="stSidebar"] .stRadio > label {
            color: #C4B5FD !important;
            font-size: 0.72rem !important;
            font-weight: 700 !important;
            letter-spacing: 0.06em !important;
            text-transform: uppercase !important;
            margin-bottom: 0.5rem !important;
        }

        section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] {
            gap: 4px !important;
        }

        section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label {
            background: transparent !important;
            border-radius: 10px !important;
            padding: 0.5rem 0.75rem !important;
            margin: 0 !important;
            border: 1px solid transparent !important;
            transition: all 0.15s ease !important;
        }

        section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label:hover {
            background: rgba(124, 58, 237, 0.25) !important;
            border-color: rgba(167, 139, 250, 0.3) !important;
        }

        section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label:has(input:checked) {
            background: var(--primary) !important;
            border-color: var(--primary-light) !important;
            box-shadow: 0 2px 8px rgba(124, 58, 237, 0.35) !important;
        }

        section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label > div {
            color: #EDE9FE !important;
            font-size: 0.88rem !important;
            font-weight: 600 !important;
        }

        section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label:has(input:checked) > div {
            color: #FFFFFF !important;
            font-weight: 700 !important;
        }

        section[data-testid="stSidebar"] .stRadio div[role="radiogroup"] > label > div:first-child {
            display: none !important;
        }

        /* Inputs sidebar */
        section[data-testid="stSidebar"] div[data-baseweb="select"] > div,
        section[data-testid="stSidebar"] .stNumberInput input,
        section[data-testid="stSidebar"] .stTextInput input {
            background: rgba(255,255,255,0.08) !important;
            border: 1px solid rgba(167,139,250,0.25) !important;
            border-radius: 10px !important;
            color: #F3F0FF !important;
        }

        section[data-testid="stSidebar"] [data-testid="stFileUploader"] {
            background: rgba(255,255,255,0.06) !important;
            border: 1px solid rgba(167,139,250,0.2) !important;
            border-radius: 12px !important;
        }

        section[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] {
            background: rgba(255,255,255,0.04) !important;
            border: 1px dashed rgba(167,139,250,0.35) !important;
            border-radius: 10px !important;
        }

        section[data-testid="stSidebar"] .small-note {
            color: #C4B5FD !important;
            font-size: 0.78rem !important;
        }

        /* ── Tipografía principal ── */
        .main .stMarkdown h1, .main .stMarkdown h2, .main .stMarkdown h3,
        .main .stMarkdown h4, .main .stMarkdown p, .main .stMarkdown li {
            color: var(--text-strong);
        }

        .section-title {
            font-size: 1.85rem;
            font-weight: 800;
            color: var(--text-strong);
            margin-top: 0.25rem;
            margin-bottom: 1.25rem;
            letter-spacing: -0.03em;
        }

        .section-subtitle {
            font-size: 1.05rem;
            color: var(--text-soft);
            margin-bottom: 1rem;
            font-weight: 600;
        }

        /* ── Hero inicio ── */
        .hero-container {
            background: linear-gradient(135deg, #EDE9FE 0%, #F5F3FF 45%, #FFFFFF 100%);
            border: 1px solid #DDD6FE;
            border-radius: 20px;
            padding: 2.5rem 2.75rem;
            margin-bottom: 1.75rem;
            box-shadow: var(--shadow-md);
            position: relative;
            overflow: hidden;
        }

        .hero-container::before {
            content: "";
            position: absolute;
            top: -40px;
            right: -40px;
            width: 200px;
            height: 200px;
            background: radial-gradient(circle, rgba(124,58,237,0.12) 0%, transparent 70%);
            pointer-events: none;
        }

        .hero-kicker {
            display: inline-block;
            padding: 0.35rem 0.85rem;
            border-radius: 999px;
            background: rgba(124, 58, 237, 0.12);
            color: var(--primary);
            font-size: 0.72rem;
            font-weight: 800;
            letter-spacing: 0.1em;
            text-transform: uppercase;
            margin-bottom: 0.85rem;
            border: 1px solid rgba(124, 58, 237, 0.2);
        }

        .hero-title {
            font-size: 2.35rem;
            font-weight: 900;
            color: var(--primary);
            margin-bottom: 0.75rem;
            line-height: 1.15;
            letter-spacing: -0.04em;
        }

        .hero-subtitle {
            font-size: 1.05rem;
            color: var(--text-soft);
            margin-bottom: 1.25rem;
            line-height: 1.65;
            max-width: 680px;
        }

        .hero-badge {
            display: inline-block;
            padding: 0.55rem 1.1rem;
            border-radius: 10px;
            background: var(--primary);
            color: #FFFFFF;
            font-size: 0.88rem;
            font-weight: 700;
            box-shadow: 0 4px 14px rgba(124, 58, 237, 0.28);
        }

        .page-header {
            background: var(--card-bg);
            border: 1px solid var(--border-soft);
            border-radius: 16px;
            padding: 1.25rem 1.5rem;
            margin-bottom: 1.5rem;
            box-shadow: var(--shadow-sm);
        }

        .page-header-title {
            font-size: 1.35rem;
            font-weight: 800;
            color: var(--text-strong);
            margin: 0 0 0.35rem 0;
        }

        .page-header-sub {
            font-size: 0.92rem;
            color: var(--text-soft);
            margin: 0;
            line-height: 1.5;
        }

        /* ── Tarjetas ── */
        .card,
        .card-accent,
        .card-green,
        .guide-card,
        .module-box {
            background: var(--card-bg);
            border: 1px solid var(--border-soft);
            border-radius: 16px;
            padding: 1.25rem 1.35rem;
            margin-bottom: 1rem;
            box-shadow: var(--shadow-sm);
            color: var(--text-strong);
        }

        .card-accent {
            border-left: 4px solid var(--primary);
            background: linear-gradient(90deg, #FAFAFF 0%, #FFFFFF 100%);
        }

        .card-green {
            border-left: 4px solid var(--primary-light);
            background: linear-gradient(90deg, #F5F3FF 0%, #FFFFFF 100%);
        }

        .guide-card {
            border-left: 3px solid var(--primary-light);
            font-size: 0.95rem;
            color: var(--text-strong);
            padding: 0.9rem 1.1rem;
        }

        .module-box {
            height: 100%;
            transition: box-shadow 0.2s ease, transform 0.2s ease;
        }

        .module-box:hover {
            box-shadow: var(--shadow-md);
            transform: translateY(-2px);
        }

        .module-title {
            font-size: 1.05rem;
            font-weight: 800;
            color: var(--text-strong);
            margin-bottom: 0.5rem;
        }

        .module-text {
            font-size: 0.9rem;
            color: var(--text-soft);
            line-height: 1.6;
        }

        .stat-card {
            background: var(--card-bg);
            border: 1px solid var(--border-soft);
            border-radius: 16px;
            padding: 1.15rem 1.25rem;
            box-shadow: var(--shadow-sm);
            height: 100%;
        }

        .stat-card-icon {
            width: 42px;
            height: 42px;
            border-radius: 12px;
            background: var(--primary-soft);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.2rem;
            margin-bottom: 0.75rem;
        }

        .stat-card-label {
            font-size: 0.78rem;
            font-weight: 700;
            color: var(--text-soft);
            text-transform: uppercase;
            letter-spacing: 0.04em;
            margin-bottom: 0.35rem;
        }

        .stat-card-value {
            font-size: 1.85rem;
            font-weight: 900;
            color: var(--text-strong);
            line-height: 1.1;
            margin-bottom: 0.25rem;
        }

        .stat-card-hint {
            font-size: 0.8rem;
            color: var(--text-soft);
        }

        .metric-box {
            background: var(--card-bg);
            border-radius: 16px;
            padding: 1.25rem;
            text-align: center;
            border: 1px solid var(--border-soft);
            box-shadow: var(--shadow-sm);
            min-height: 110px;
        }

        .metric-title {
            font-size: 0.78rem;
            color: var(--text-soft);
            margin-bottom: 0.5rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }

        .metric-value {
            font-size: 1.75rem;
            font-weight: 900;
            color: var(--primary);
            line-height: 1.2;
        }

        .info-tag {
            display: inline-block;
            padding: 0.45rem 0.9rem;
            border-radius: 999px;
            background: var(--primary-soft);
            color: var(--primary);
            font-size: 0.82rem;
            font-weight: 700;
            border: 1px solid #DDD6FE;
            margin-top: 0.5rem;
        }

        .formula-box {
            background: #FAFAFF;
            border: 1px dashed #C4B5FD;
            border-radius: 12px;
            padding: 0.9rem 1.1rem;
            margin: 0.75rem 0;
            color: var(--text-strong);
            font-size: 0.92rem;
        }

        .panel-card {
            background: var(--card-bg);
            border: 1px solid var(--border-soft);
            border-radius: 16px;
            padding: 1.35rem;
            box-shadow: var(--shadow-sm);
            margin-bottom: 1rem;
        }

        .panel-card-title {
            font-size: 1rem;
            font-weight: 800;
            color: var(--text-strong);
            margin-bottom: 0.35rem;
        }

        .panel-card-sub {
            font-size: 0.85rem;
            color: var(--text-soft);
            margin-bottom: 1rem;
        }

        .small-note {
            color: var(--text-soft);
            font-size: 0.85rem;
            line-height: 1.5;
        }

        /* ── Controles principales ── */
        .main div[data-baseweb="select"] > div,
        .main .stNumberInput input,
        .main .stTextInput input,
        .main .stTextArea textarea {
            border-radius: 10px !important;
            border: 1px solid var(--border-soft) !important;
            background: var(--card-bg) !important;
            color: var(--text-strong) !important;
        }

        .main .stButton > button {
            border-radius: 10px !important;
            background: var(--primary) !important;
            color: #FFFFFF !important;
            border: none !important;
            font-weight: 700 !important;
            padding: 0.55rem 1.1rem !important;
            box-shadow: 0 2px 8px rgba(124, 58, 237, 0.25) !important;
            transition: all 0.15s ease !important;
        }

        .main .stButton > button:hover {
            background: #6D28D9 !important;
            box-shadow: 0 4px 12px rgba(124, 58, 237, 0.35) !important;
        }

        .main .stButton > button[kind="secondary"] {
            background: var(--card-bg) !important;
            color: var(--primary) !important;
            border: 1px solid #DDD6FE !important;
            box-shadow: none !important;
        }

        .main .stFormSubmitButton > button {
            border-radius: 10px !important;
            background: var(--primary) !important;
            color: #FFFFFF !important;
            border: none !important;
            font-weight: 700 !important;
            box-shadow: 0 2px 8px rgba(124, 58, 237, 0.25) !important;
        }

        .main .stFormSubmitButton > button:hover {
            background: #6D28D9 !important;
        }

        /* Alertas suaves */
        .main .stAlert {
            border-radius: 12px !important;
            border: 1px solid var(--border-soft) !important;
            box-shadow: var(--shadow-sm) !important;
        }

        div[data-testid="stNotificationContentWarning"] {
            background: #FFFBEB !important;
            color: #92400E !important;
        }

        div[data-testid="stNotificationContentInfo"] {
            background: #EFF6FF !important;
            color: #1E40AF !important;
        }

        div[data-testid="stNotificationContentSuccess"] {
            background: #ECFDF5 !important;
            color: #065F46 !important;
        }

        div[data-testid="stNotificationContentError"] {
            background: #FEF2F2 !important;
            color: #991B1B !important;
        }

        /* Tablas */
        .stDataFrame {
            border-radius: 12px !important;
            overflow: hidden;
            border: 1px solid var(--border-soft) !important;
            background: var(--card-bg) !important;
            box-shadow: var(--shadow-sm) !important;
        }

        .stDataFrame [data-testid="stDataFrameResizable"] {
            background: var(--card-bg) !important;
        }

        /* Expanders */
        .streamlit-expanderHeader {
            background: var(--card-bg) !important;
            border-radius: 12px !important;
            border: 1px solid var(--border-soft) !important;
            font-weight: 600 !important;
            color: var(--text-strong) !important;
        }

        details[data-testid="stExpander"] {
            background: var(--card-bg) !important;
            border: 1px solid var(--border-soft) !important;
            border-radius: 12px !important;
            box-shadow: var(--shadow-sm) !important;
            margin-bottom: 0.75rem !important;
        }

        /* Gráficos Plotly */
        .js-plotly-plot .plotly .main-svg {
            background: transparent !important;
        }

        [data-testid="stPlotlyChart"] {
            background: var(--card-bg) !important;
            border: 1px solid var(--border-soft) !important;
            border-radius: 16px !important;
            padding: 0.5rem !important;
            box-shadow: var(--shadow-sm) !important;
        }

        /* Slider */
        .stSlider [data-baseweb="slider"] div[role="slider"] {
            background: var(--primary) !important;
        }

        .tag-box {
            display: inline-block;
            padding: 0.45rem 0.9rem;
            border-radius: 999px;
            background: var(--primary-soft);
            color: var(--primary);
            font-size: 0.82rem;
            font-weight: 700;
            border: 1px solid #DDD6FE;
            margin-top: 0.5rem;
        }
    </style>
    """, unsafe_allow_html=True)


def _obtener_stats_biblioteca():
    """Métricas de la biblioteca textual para el dashboard de inicio."""
    bib = st.session_state.get("biblioteca_textos")
    if bib is None or bib.vacia():
        return {
            "documentos": 0,
            "palabras": 0,
            "comparaciones": 0,
            "interseccion": 0,
            "humanos": 0,
            "ia": 0,
        }

    docs = bib.documentos
    humanos = sum(1 for d in docs if d.fuente.value == "Humano")
    ia = len(docs) - humanos
    interseccion = st.session_state.get("ultima_interseccion")
    num_inter = len(interseccion.palabras) if interseccion else 0

    return {
        "documentos": len(docs),
        "palabras": sum(d.total_palabras for d in docs),
        "comparaciones": 1 if humanos > 0 and ia > 0 else 0,
        "interseccion": num_inter,
        "humanos": humanos,
        "ia": ia,
    }


def mostrar_sidebar_brand():
    st.sidebar.markdown("""
    <div class="sidebar-brand" style="padding: 0.5rem 0 1rem 0;">
        <div style="font-size:1.6rem; margin-bottom:0.35rem;">📊</div>
        <p class="sidebar-brand-title">Tutor Estadístico<br>Interactivo</p>
        <p class="sidebar-brand-sub">Menú del sistema</p>
    </div>
    """, unsafe_allow_html=True)


def mostrar_sidebar_footer():
    st.sidebar.markdown("""
    <div class="sidebar-footer">
        <p>🎓 Tutor Estadístico — Plataforma educativa para análisis de datos.</p>
    </div>
    """, unsafe_allow_html=True)


def mostrar_encabezado():
    st.markdown("""
    <div class="page-header">
        <p class="page-header-title">Tutor Estadístico Interactivo</p>
        <p class="page-header-sub">
            Plataforma para analizar datos, mostrar fórmulas, explicar procedimientos
            y guiar paso a paso al usuario en cada módulo del sistema.
        </p>
    </div>
    """, unsafe_allow_html=True)


def _stat_card(icono, etiqueta, valor, hint):
    return f"""
    <div class="stat-card">
        <div class="stat-card-icon">{icono}</div>
        <div class="stat-card-label">{etiqueta}</div>
        <div class="stat-card-value">{valor}</div>
        <div class="stat-card-hint">{hint}</div>
    </div>
    """


def mostrar_inicio():
    stats = _obtener_stats_biblioteca()

    st.markdown("""
    <div class="hero-container">
        <div class="hero-kicker">Plataforma estadística</div>
        <div class="hero-title">Tutor Estadístico Interactivo</div>
        <div class="hero-subtitle">
            Selecciona un módulo del menú para comenzar a explorar. Analiza datos numéricos,
            genera reportes descriptivos y compara textos humanos frente a contenido generado por IA.
        </div>
        <div class="hero-badge">📖 Análisis guiado</div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(_stat_card("📄", "Documentos", stats["documentos"], "En la biblioteca textual"), unsafe_allow_html=True)
    with c2:
        st.markdown(_stat_card("📝", "Palabras analizadas", f"{stats['palabras']:,}".replace(",", "."), "Total procesadas"), unsafe_allow_html=True)
    with c3:
        st.markdown(_stat_card("📊", "Comparaciones", stats["comparaciones"], "Humano vs IA disponible"), unsafe_allow_html=True)
    with c4:
        inter_val = stats["interseccion"] if stats["interseccion"] else "—"
        st.markdown(_stat_card("🔗", "Intersección", inter_val, "Palabras en común"), unsafe_allow_html=True)

    st.markdown('<div class="section-subtitle">Descripción general</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card-accent">
    Esta aplicación permite cargar datos desde un archivo de Excel, seleccionar una hoja de trabajo,
    decidir si se analizará la población completa o una muestra automática, y aplicar distintos módulos
    estadísticos mostrando resultados, fórmulas y procedimiento.
    </div>
    """, unsafe_allow_html=True)

    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown(f"""
        <div class="panel-card">
            <div class="panel-card-title">Humano vs IA</div>
            <div class="panel-card-sub">Compara vocabulario entre fuentes humanas y de inteligencia artificial.</div>
            <div style="display:flex; gap:12px; margin-bottom:12px;">
                <div style="flex:1; background:#F5F3FF; border-radius:12px; padding:12px; text-align:center; border:1px solid #DDD6FE;">
                    <div style="font-size:0.72rem; color:#6B7280; font-weight:700; text-transform:uppercase;">Documentos humanos</div>
                    <div style="font-size:1.5rem; font-weight:900; color:#7C3AED;">{stats['humanos']}</div>
                </div>
                <div style="flex:1; background:#F5F3FF; border-radius:12px; padding:12px; text-align:center; border:1px solid #DDD6FE;">
                    <div style="font-size:0.72rem; color:#6B7280; font-weight:700; text-transform:uppercase;">Documentos IA</div>
                    <div style="font-size:1.5rem; font-weight:900; color:#7C3AED;">{stats['ia']}</div>
                </div>
            </div>
            <div style="font-size:0.88rem; color:#6B7280;">
                {'Hay ' + str(stats['interseccion']) + ' palabra(s) en intersección registrada.' if stats['interseccion'] else 'Carga documentos en Análisis de textos para comparar.'}
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col_b:
        st.markdown("""
        <div class="panel-card">
            <div class="panel-card-title">Guía rápida</div>
            <div class="panel-card-sub">Pasos para comenzar con el Primer y Segundo Momento.</div>
            <div class="guide-card"><b>1.</b> Sube Excel desde la barra lateral.</div>
            <div class="guide-card"><b>2.</b> Elige un módulo del Primer Momento.</div>
            <div class="guide-card"><b>3.</b> En Segundo Momento, carga textos y compara fuentes.</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-subtitle">Módulos principales</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="module-box">
            <div class="module-title">Probabilidad y muestreo</div>
            <div class="module-text">
                Incluye muestreo probabilístico, tipos de variables, probabilidad básica,
                espacio muestral y eventos.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="module-box">
            <div class="module-title">Análisis descriptivo</div>
            <div class="module-text">
                Permite calcular tendencia central, dispersión, medidas especiales,
                frecuencias, posición y forma.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="module-box">
            <div class="module-title">Análisis textual</div>
            <div class="module-text">
                Contador de palabras, biblioteca de documentos, intersección de términos
                y comparación Humano vs IA.
            </div>
        </div>
        """, unsafe_allow_html=True)


def mostrar_tarjeta_modulo(titulo, texto):
    st.markdown(f"""
    <div class="card-accent">
    <b>{titulo}</b><br><br>
    {texto}
    </div>
    """, unsafe_allow_html=True)


def mostrar_metrica(titulo, valor):
    st.markdown(f"""
    <div class="metric-box">
        <div class="metric-title">{titulo}</div>
        <div class="metric-value">{valor}</div>
    </div>
    """, unsafe_allow_html=True)


def mostrar_tag(texto):
    st.markdown(f"""
    <div class="info-tag">{texto}</div>
    """, unsafe_allow_html=True)
