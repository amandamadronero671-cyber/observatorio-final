"""
Observatorio Estadístico – Infraestructura Vial y Crecimiento Económico de Nariño
Producto 2 | Artículo: Madroñero Muñoz & Muñoz López (2026) – Universidad de Nariño

LIMITACIÓN FUNDAMENTAL:
Las series armonizadas de estado vial y PIB real departamental 2015–2025
NO están cerradas. Esta aplicación NO inventa coeficientes ni series.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from scipy import stats

# =============================================================================
# CONFIGURACIÓN DE LA PÁGINA
# =============================================================================
st.set_page_config(
    page_title="Observatorio Nariño | Infraestructura & Crecimiento",
    page_icon="🛣️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =============================================================================
# DATOS EMBEBIDOS (exclusivamente del artículo)
# =============================================================================

DF_RED = pd.DataFrame({
    "categoria": ["Primaria (INVÍAS)", "Secundaria", "Terciaria", "Total"],
    "longitud_km": [768, 1371, 5488, 7627],
    "participacion_pct": [10.1, 18.0, 72.0, 100.0],
    "responsable": ["INVÍAS", "Departamento / Gobernación", "Municipios / Departamento", "—"],
    "estado_dato": ["Fuente secundaria", "Fuente secundaria", "Fuente secundaria", "Verificado"],
})

DF_ECO = pd.DataFrame({
    "Indicador": [
        "PIB Nariño (precios corrientes)",
        "Participación en el PIB nacional",
        "Posición entre 33 entidades territoriales",
        "Participación en el PIB región Pacífica",
        "Variación real del PIB de Nariño",
        "Variación real del PIB nacional",
        "Variación real del PIB región Pacífica",
    ],
    "Valor": [25835, 1.51, 18, 11.2, -0.1, 1.6, 2.1],
    "Unidad": [
        "miles de millones de pesos",
        "%",
        "puesto",
        "%",
        "%",
        "%",
        "%",
    ],
    "Año": [2024, 2024, 2024, 2024, 2023, 2024, 2024],
    "Carácter": ["Preliminar"] * 7,
    "Fuente": [
        "DANE (2025)",
        "Cálculo propio con DANE (2025)",
        "DANE (2025)",
        "DANE (2025)",
        "DANE (2024)",
        "DANE (2025)",
        "DANE (2025)",
    ],
})

DF_AUDITORIA = pd.DataFrame({
    "Fuente": ["DANE", "INVÍAS", "Gobernación de Nariño", "Literatura"],
    "Datos buscados": [
        "PIB real, crecimiento y valor agregado por actividad 2015–2025",
        "Estado anual de la red primaria a su cargo",
        "Red secundaria y terciaria, mantenimiento, mejoramiento e informes",
        "Teorías, métodos y hallazgos",
    ],
    "Estado": ["Parcial", "Por verificar", "Por verificar", "Revisada"],
    "Precaución": [
        "Puntos 2023 y 2024 verificados. Verificar año base y carácter preliminar.",
        "No generalizar a redes secundaria y terciaria.",
        "Longitudes de fuente secundaria. Distinguir metas de obras ejecutadas.",
        "15 referencias. No trasladar resultados de otros países/escalas sin contexto.",
    ],
})

# =============================================================================
# FUNCIONES DE CÁLCULO (potencia)
# =============================================================================

def r_critico(n: int, alpha: float = 0.05) -> float:
    gl = n - 2
    t_crit = stats.t.ppf(1 - alpha / 2, gl)
    return t_crit / np.sqrt(gl + t_crit**2)


def potencia_correlacion(n: int, rho: float, alpha: float = 0.05) -> float:
    if n < 3:
        return np.nan
    z_rho = 0.5 * np.log((1 + rho) / (1 - rho))
    se = 1 / np.sqrt(n - 3)
    z_crit = stats.norm.ppf(1 - alpha / 2)
    return float(
        stats.norm.cdf(-z_crit - z_rho / se)
        + (1 - stats.norm.cdf(z_crit - z_rho / se))
    )


def tabla_potencia() -> pd.DataFrame:
    filas = []
    for esp, n in [
        ("g_t con E_t (2015–2025)", 11),
        ("g_t con E_t−1 o ΔE_t o sin 2020", 10),
        ("g_t con E_t−2 o sin 2020 ni 2025pr", 9),
    ]:
        filas.append({
            "Especificación": esp,
            "n": n,
            "gl": n - 2,
            "|r| crítico": round(r_critico(n), 3),
            "Potencia (ρ=0,5)": round(potencia_correlacion(n, 0.5), 3),
            "Potencia (ρ=0,7)": round(potencia_correlacion(n, 0.7), 3),
        })
    return pd.DataFrame(filas)


# =============================================================================
# SIDEBAR
# =============================================================================

st.sidebar.title("🛣️ Observatorio Nariño")
st.sidebar.markdown("**Infraestructura vial y crecimiento económico**")
st.sidebar.markdown("---")

seccion = st.sidebar.radio(
    "Navegación",
    [
        "🏠 Inicio",
        "🛣️ Red vial",
        "📈 Economía",
        "⚡ Potencia estadística",
        "🔬 Metodología (M1–M3)",
        "📋 Auditoría de fuentes",
        "📌 Lineamientos",
    ],
)

st.sidebar.markdown("---")
st.sidebar.info(
    "**Limitación fundamental**\n\n"
    "Las series armonizadas de estado vial y PIB real 2015–2025 "
    "**no están cerradas**. No se reportan estimaciones del efecto de las vías."
)
st.sidebar.caption("Artículo: Madroñero Muñoz & Muñoz López (2026)\nUniversidad de Nariño")

# =============================================================================
# SECCIÓN: INICIO
# =============================================================================

if seccion == "🏠 Inicio":
    st.title("Observatorio Estadístico")
    st.subheader("Estado de la infraestructura vial y crecimiento económico del departamento de Nariño, 2015–2025")

    st.markdown("""
    **Autores del artículo:** Amanda Lucía Madroñero Muñoz · Jhon Alexander Muñoz López  
    **Institución:** Universidad de Nariño – Programa de Economía  
    **Tipo:** Seminario de Investigación Regional 2 · Artículo final · Noviembre 2026
    """)

    st.markdown("---")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Red vial total", "7.627 km")
    with col2:
        st.metric("Participación PIB nacional", "1,51 %", help="2024 preliminar")
    with col3:
        st.metric("Umbral |r| detectable (n=11)", "≥ 0,60")

    st.markdown("### Pregunta de investigación")
    st.info(
        "¿Cómo se relaciona el **estado de la infraestructura vial** con el "
        "**crecimiento económico** del departamento de Nariño durante 2015–2025?"
    )

    st.markdown("### Hipótesis")
    c1, c2 = st.columns(2)
    with c1:
        st.success("**H1** — Mejores condiciones observables de la red vial se asocian positivamente con el crecimiento del PIB real departamental.")
    with c2:
        st.warning("**H0** — No existe asociación estadísticamente significativa.")
    st.caption("Se trata de hipótesis de **asociación**, no de causalidad.")

    st.markdown("### Objetivos específicos")
    st.markdown("""
    1. **OE1** — Caracterizar la evolución del estado, la cobertura, el mantenimiento y el mejoramiento de la red vial.
    2. **OE2** — Analizar el comportamiento del PIB, su tasa de crecimiento y las principales actividades económicas.
    3. **OE3** — Formular lineamientos para la planeación vial departamental, derivados exclusivamente de la evidencia.
    """)

    st.markdown("### Limitación fundamental del estudio")
    st.error(
        "**Las series armonizadas de estado vial y de PIB real departamental 2015–2025 no están cerradas.**\n\n"
        "Por esta razón el artículo (y este observatorio) **no reportan una estimación del efecto de las vías**, "
        "ni contrastan H1 con coeficientes numéricos. No se inventan datos."
    )

# =============================================================================
# SECCIÓN: RED VIAL
# =============================================================================

elif seccion == "🛣️ Red vial":
    st.title("Estructura de la red vial de Nariño")
    st.caption("Sección 7.1 del artículo · Fuente secundaria: Tobar-Insuasty (2024)")

    # Métricas
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total", "7.627 km")
    c2.metric("Primaria (INVÍAS)", "768 km", "10,1 %")
    c3.metric("Secundaria", "1.371 km", "18,0 %")
    c4.metric("Terciaria", "5.488 km", "72,0 %")

    st.markdown("---")

    col_t, col_g = st.columns([1, 1.2])

    with col_t:
        st.markdown("#### Tabla de estructura")
        st.dataframe(
            DF_RED,
            use_container_width=True,
            hide_index=True,
        )
        st.caption("Los porcentajes se calculan sobre la suma de las tres categorías.")

    with col_g:
        st.markdown("#### Distribución por categoría")
        df_plot = DF_RED[DF_RED["categoria"] != "Total"].copy()
        fig = px.bar(
            df_plot,
            x="longitud_km",
            y="categoria",
            orientation="h",
            text=df_plot.apply(lambda r: f"{r['longitud_km']:.0f} km ({r['participacion_pct']:.1f} %)", axis=1),
            color="categoria",
            color_discrete_map={
                "Primaria (INVÍAS)": "#1f77b4",
                "Secundaria": "#ff7f0e",
                "Terciaria": "#2ca02c",
            },
            labels={"longitud_km": "Longitud (km)", "categoria": ""},
        )
        fig.update_traces(textposition="outside")
        fig.update_layout(
            showlegend=False,
            height=320,
            margin=dict(l=20, r=20, t=30, b=20),
            xaxis_range=[0, 7000],
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.markdown("### Consecuencia de medición (limitación de cobertura)")
    st.warning(
        """
        Un indicador de estado construido **solo con el reporte de INVÍAS** describe aproximadamente 
        **una décima parte** de la red (10,1 %). La mayor parte de los caminos que conectan veredas 
        y cabeceras (red terciaria = 72 %) queda fuera.

        Si el crecimiento depende de la accesibilidad de los productores, el indicador disponible 
        **subestima la variación relevante** y puede sesgar la asociación hacia cero.

        **Por esa razón este observatorio reporta la cobertura por categoría y no extrapola 
        la red primaria al total departamental.**
        """
    )

    st.markdown("### Distinción conceptual clave")
    c1, c2, c3 = st.columns(3)
    c1.info("**Inversión**\n\nRecursos destinados a construir, mantener o mejorar vías.")
    c2.info("**Cobertura**\n\nExtensión de la red (kilómetros).")
    c3.info("**Estado**\n\nCondición física y funcional que determina la aptitud de servicio.")
    st.caption("El artículo se concentra en el **estado**, no en la inversión ni en la extensión.")

# =============================================================================
# SECCIÓN: ECONOMÍA
# =============================================================================

elif seccion == "📈 Economía":
    st.title("Indicadores económicos verificados")
    st.caption("Tabla 7 del artículo · Fuentes oficiales DANE")

    c1, c2, c3 = st.columns(3)
    c1.metric("PIB Nariño 2024pr", "25.835 miles de millones", help="Precios corrientes")
    c2.metric("Participación nacional", "1,51 %")
    c3.metric("Posición entre 33 entidades", "18.º")

    c4, c5, c6 = st.columns(3)
    c4.metric("Participación región Pacífica", "11,2 %")
    c5.metric("Variación real Nariño 2023pr", "−0,1 %", delta="-0.1%", delta_color="inverse")
    c6.metric("Variación real nacional 2024pr", "1,6 %")

    st.markdown("---")
    st.markdown("#### Tabla completa de indicadores")
    st.dataframe(DF_ECO, use_container_width=True, hide_index=True)

    st.markdown("---")
    st.markdown("### Notas importantes")
    st.info(
        """
        - Todas las cifras de 2023 y 2024 son **preliminares (pr)** y pueden revisarse.
        - La serie completa de PIB real departamental 2015–2025 está **pendiente de extracción**.
        - En 2023 preliminar, Nariño figura junto con San Andrés, Arauca y Cauca entre los 
          departamentos con variación real negativa.
        - En 2024 preliminar la región Pacífica creció 2,1 % (agricultura +7,7 %; construcción −7,5 %).
        - Estas dinámicas sectoriales constituyen una **variable omitida plausible** para cualquier 
          análisis de asociación con el estado vial.
        """
    )

# =============================================================================
# SECCIÓN: POTENCIA ESTADÍSTICA
# =============================================================================

elif seccion == "⚡ Potencia estadística":
    st.title("Potencia estadística y sensibilidad del diseño")
    st.caption("Sección 7.3 del artículo · Cálculos propios a partir de la distribución t y transformación de Fisher")

    df_pot = tabla_potencia()

    st.markdown("#### Tabla 8 – Correlación mínima detectable")
    st.dataframe(df_pot, use_container_width=True, hide_index=True)

    st.markdown("---")

    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown("##### (a) |r| crítico según n")
        ns = list(range(7, 16))
        r_crits = [r_critico(n) for n in ns]
        fig_a = go.Figure()
        fig_a.add_trace(go.Scatter(
            x=ns, y=r_crits, mode="lines+markers",
            name="|r| crítico", line=dict(color="#1f77b4", width=2),
        ))
        fig_a.add_hline(y=0.60, line_dash="dash", line_color="gray",
                        annotation_text="|r| = 0,60")
        fig_a.update_layout(
            xaxis_title="Número de observaciones (n)",
            yaxis_title="|r| crítico (α = 0,05 bilateral)",
            height=360,
            margin=dict(l=20, r=20, t=30, b=20),
        )
        st.plotly_chart(fig_a, use_container_width=True)

    with col_b:
        st.markdown("##### (b) Potencia según ρ poblacional")
        rhos = np.linspace(0.1, 0.9, 17)
        fig_b = go.Figure()
        for n, color, symbol in [(9, "#d62728", "square"), (10, "#ff7f0e", "triangle-up"), (11, "#2ca02c", "circle")]:
            pots = [potencia_correlacion(n, r) for r in rhos]
            fig_b.add_trace(go.Scatter(
                x=rhos, y=pots, mode="lines+markers",
                name=f"n = {n}", line=dict(color=color, width=2),
                marker=dict(symbol=symbol),
            ))
        fig_b.add_hline(y=0.80, line_dash="dash", line_color="gray",
                        annotation_text="Potencia 80 %")
        fig_b.update_layout(
            xaxis_title="Correlación poblacional (ρ)",
            yaxis_title="Potencia de la prueba",
            yaxis_range=[0, 1.05],
            height=360,
            margin=dict(l=20, r=20, t=30, b=20),
        )
        st.plotly_chart(fig_b, use_container_width=True)

    st.markdown("---")
    st.markdown("### Interpretación clave")
    st.warning(
        """
        Con **11 observaciones** solo correlaciones de al menos **|r| ≥ 0,60** resultan significativas al 5 %.  
        Con 9 observaciones el umbral sube a **0,67**.

        Si la correlación poblacional fuera **0,5**, la probabilidad de detectarla estaría entre 
        **27 % y 34 %**, muy por debajo del 80 % usual en diseño de estudios.

        **Consecuencia:** no rechazar H0 **no prueba ausencia de efecto**. Las estimaciones 
        (cuando existan las series) deben presentarse siempre con intervalos y análisis de sensibilidad.
        """
    )

    # Calculadora interactiva
    st.markdown("### Calculadora de potencia interactiva")
    c1, c2 = st.columns(2)
    with c1:
        n_user = st.slider("Número de observaciones (n)", 5, 30, 11)
    with c2:
        rho_user = st.slider("Correlación poblacional (ρ)", 0.1, 0.95, 0.5, 0.05)

    rc = r_critico(n_user)
    pot = potencia_correlacion(n_user, rho_user)

    m1, m2, m3 = st.columns(3)
    m1.metric("|r| crítico (α=0,05)", f"{rc:.3f}")
    m2.metric(f"Potencia (ρ={rho_user})", f"{pot:.1%}")
    m3.metric("Grados de libertad", n_user - 2)

# =============================================================================
# SECCIÓN: METODOLOGÍA
# =============================================================================

elif seccion == "🔬 Metodología (M1–M3)":
    st.title("Enfoques metodológicos")
    st.caption("Secciones 5.2 y 6.4 del artículo · Triangulación de enfoques")

    st.markdown("""
    El artículo confronta **tres enfoques operables** con los datos de Nariño y descarta 
    otros tres por exigencias de datos que no se satisfacen.
    """)

    # M1
    with st.expander("**M1 – Correlación (Pearson / Spearman) + Fisher + permutación**", expanded=True):
        st.markdown(r"""
        **Especificación:** correlación entre \( g_t \) (crecimiento real del PIB) y \( E_{t-k} \) (estado vial rezagado).

        | Elemento | Detalle |
        |----------|---------|
        | Ventajas | Pocos supuestos; inferencia exacta por permutación; transparente |
        | Limitaciones | Sin controles; baja potencia (27–34 % para ρ=0,5); no identifica causalidad |
        | Viabilidad | Operable con la serie departamental |
        | Estado actual | **Pendiente** (series no cerradas) |
        """)
        st.dataframe(pd.DataFrame({
            "Rezago k": [0, 1, 2],
            "n máximo": [11, 10, 9],
            "r Pearson": ["Pendiente"] * 3,
            "IC 95 % Fisher": ["Pendiente"] * 3,
            "p exacto (permutación)": ["Pendiente"] * 3,
            "ρ Spearman": ["Pendiente"] * 3,
        }), use_container_width=True, hide_index=True)

    # M2
    with st.expander("**M2 – Regresión parsimoniosa con errores Newey-West**"):
        st.markdown(r"""
        **Especificación:**  
        \( g_t = \alpha + \beta E_{t-k} + \gamma g^{COL}_t + \varepsilon_t \)

        | Elemento | Detalle |
        |----------|---------|
        | Ventajas | Magnitud del coeficiente; control del ciclo nacional |
        | Limitaciones | 8–9 grados de libertad; HAC poco fiable; máximo dos regresores |
        | Viabilidad | Operable si cierran las series |
        | Estado actual | **Pendiente** (series no cerradas) |
        """)
        st.dataframe(pd.DataFrame({
            "Parámetro": ["α", "β (estado vial)", "γ (crecimiento nacional)"],
            "Estimación": ["Pendiente"] * 3,
            "Error estándar HAC": ["Pendiente"] * 3,
            "IC 95 %": ["Pendiente"] * 3,
            "Valor p": ["Pendiente"] * 3,
        }), use_container_width=True, hide_index=True)

    # M3
    with st.expander("**M3 – Panel municipal con efectos fijos**"):
        st.markdown(r"""
        **Especificación:**  
        \( g_{it} = \alpha_i + \lambda_t + \beta E_{it-1} + \varepsilon_{it} \)

        | Elemento | Detalle |
        |----------|---------|
        | Ventajas | Mayor n; controla heterogeneidad fija no observada |
        | Limitaciones | Requiere series municipales comparables de estado vial y PIB/proxy |
        | Viabilidad | **Condicionado** a disponibilidad de series |
        | Estado actual | Series municipales **por verificar** |
        """)

    st.markdown("---")
    st.markdown("### Enfoques descartados")
    st.dataframe(pd.DataFrame({
        "Enfoque": [
            "VAR / Cointegración",
            "Diferencia en diferencias / Control sintético",
            "Variables instrumentales",
        ],
        "Motivo de descarte": [
            "11 observaciones no permiten estimación confiable",
            "No hay evento de intervención ni grupo de control definidos",
            "No se identificó instrumento válido a escala departamental",
        ],
    }), use_container_width=True, hide_index=True)

    st.markdown("---")
    st.markdown("### Criterios de lectura conjunta (cuando existan estimaciones)")
    st.success(
        """
        1. **Coincidencia de signo** entre M1, M2 y M3.  
        2. **Orden de magnitud comparable**.  
        3. **Estabilidad** ante ejercicios de robustez (leave-one-out, exclusión de 2020, 
           años preliminares, Pearson vs Spearman, indicador alternativo, cambio de rezago).

        La consistencia entre enfoques se considera más informativa que la significancia 
        de cualquiera de ellos por separado.
        """
    )

# =============================================================================
# SECCIÓN: AUDITORÍA DE FUENTES
# =============================================================================

elif seccion == "📋 Auditoría de fuentes":
    st.title("Auditoría de disponibilidad de la información")
    st.caption("Tabla 9 del artículo")

    st.dataframe(DF_AUDITORIA, use_container_width=True, hide_index=True)

    st.markdown("---")
    st.markdown("### Hallazgos relevantes para el diseño")

    c1, c2 = st.columns(2)
    with c1:
        st.warning(
            """
            **Cobertura temporal del estado vial de las redes secundaria y terciaria**  
            es la mayor incertidumbre. Sin series anuales comparables, la variable 
            explicativa queda limitada a la red primaria → sesgo de medición descrito 
            en la sección de red vial.
            """
        )
    with c2:
        st.warning(
            """
            **Distinción meta vs ejecución**  
            Obliga a excluir de las variables de mantenimiento y mejoramiento 
            todo dato que provenga solo de planes de desarrollo. 
            Solo se incluyen obras verificablemente ejecutadas.
            """
        )

    st.markdown("### Clasificación de estados de la información")
    st.markdown("""
    | Estado | Significado |
    |--------|-------------|
    | **Verificado** | Confirmado en fuente oficial o calculado en el artículo |
    | **Parcial** | Puntos sueltos verificados; serie completa pendiente |
    | **Por verificar** | La fuente existe pero las series no se han descargado/armonizado |
    | **Fuente secundaria** | Reportado por terceros; requiere contraste con primaria |
    | **Pendiente** | Serie armonizada 2015–2025 no cerrada; no se estima |
    """)

# =============================================================================
# SECCIÓN: LINEAMIENTOS
# =============================================================================

elif seccion == "📌 Lineamientos":
    st.title("Lineamientos para la planeación vial departamental")
    st.caption("Sección 9 del artículo · Derivados exclusivamente de la evidencia verificada (OE3)")

    st.markdown("""
    Los siguientes lineamientos **no se basan en coeficientes estimados** 
    (porque las series no están cerradas). Se derivan de la evidencia descriptiva 
    y del diagnóstico metodológico del estudio.
    """)

    st.markdown("---")

    st.markdown("### 1. Producir y publicar series anuales comparables de estado vial")
    st.info(
        "Para las redes **secundaria y terciaria**, que constituyen el **90 %** de la extensión total. "
        "Sin estas series la variable de interés (estado) queda limitada a la red primaria."
    )

    st.markdown("### 2. Distinguir metas planeadas de obras ejecutadas")
    st.info(
        "En los informes de gestión debe quedar explícita la diferencia entre lo programado "
        "y lo efectivamente construido o intervenido. Las metas de planes de desarrollo "
        "no deben tratarse como obras realizadas."
    )

    st.markdown("### 3. Documentar cambios de metodología y de clasificación")
    st.info(
        "Para evitar rupturas no identificables en las series. Cada cambio de definición, "
        "cobertura o método de medición debe quedar registrado con fecha y descripción."
    )

    st.markdown("### 4. Habilitar series municipales comparables")
    st.info(
        "Ampliaría la potencia de los análisis (M3) y permitiría controlar la heterogeneidad "
        "espacial que el agregado departamental oculta."
    )

    st.markdown("---")
    st.markdown("### Limitaciones del estudio (declaradas)")
    st.error(
        """
        1. **Cobertura parcial** de la fuente de estado vial (solo red primaria ≈ 10,1 %).  
        2. **Longitud de la serie** (9–11 observaciones anuales → baja potencia).  
        3. **Carácter preliminar** de las cifras recientes (2023–2024).  
        4. **Naturaleza secundaria** de las longitudes de red (Tobar-Insuasty 2024).
        """
    )

    st.markdown("### Línea de trabajo futura")
    st.success(
        "Completar las salidas de las Tablas 10–13 con las series armonizadas "
        "y evaluar la escala municipal cuando existan datos comparables."
    )

# =============================================================================
# PIE DE PÁGINA
# =============================================================================

st.markdown("---")
st.caption(
    "Observatorio construido a partir del artículo de Madroñero Muñoz & Muñoz López (2026) · "
    "Universidad de Nariño · Producto tecnológico 2 · Noviembre 2026 · "
    "Los datos mostrados provienen exclusivamente del artículo. No se inventan series ni coeficientes."
)
