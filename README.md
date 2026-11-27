# Observatorio Estadístico – Infraestructura Vial y Crecimiento Económico de Nariño (2015–2025)

**Producto 2** del artículo científico:

> Madroñero Muñoz, A. L., & Muñoz López, J. A. (2026).  
> *Estado de la infraestructura vial y crecimiento económico del departamento de Nariño, 2015–2025*.  
> Universidad de Nariño – Programa de Economía.

---

## ¿Qué es este observatorio?

Una aplicación web interactiva que permite:

- Consultar la estructura de la red vial del departamento.
- Visualizar los indicadores económicos oficiales verificados.
- Explorar el análisis de potencia estadística del diseño.
- Revisar el estado de la auditoría de fuentes.
- Consultar las salidas estructuradas de los enfoques metodológicos (M1, M2, M3).
- Entender las limitaciones del estudio de forma transparente.

**No inventa datos.** Todas las cifras provienen exclusivamente del artículo. Las series armonizadas de estado vial y PIB real 2015–2025 no están cerradas; por tanto, las estimaciones aparecen como «Pendiente».

---

## Cómo ejecutar

### Opción 1 – Local

```bash
cd producto2
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Se abrirá automáticamente en `http://localhost:8501`.

### Opción 2 – Google Colab (vía túnel)

```python
!pip install streamlit pandas numpy scipy matplotlib plotly -q
!npm install -g localtunnel
# Sube app.py y ejecuta:
!streamlit run app.py &
!npx localtunnel --port 8501
```

---

## Estructura de la aplicación

| Sección | Contenido |
|---------|-----------|
| **Inicio** | Resumen ejecutivo, pregunta de investigación, hipótesis y limitaciones |
| **Red vial** | Estructura (7.627 km), participación por categoría, limitación de cobertura |
| **Economía** | Indicadores oficiales verificados (PIB, participaciones, variaciones) |
| **Potencia estadística** | Tabla 8 + gráficos interactivos de sensibilidad del diseño |
| **Metodología** | Enfoques M1, M2, M3 y estado de las salidas estructuradas |
| **Auditoría de fuentes** | Estado de cada fuente (DANE, INVÍAS, Gobernación) |
| **Lineamientos** | Recomendaciones derivadas de la evidencia verificada |

---

## Limitación fundamental (no negociable)

Las series armonizadas de **estado vial** y **PIB real departamental** para 2015–2025 **no están cerradas**.

Por esta razón el observatorio:

- No muestra coeficientes de correlación ni de regresión inventados.
- Marca las estimaciones de M1, M2 y M3 como **Pendiente**.
- Distingue claramente entre datos verificados, parciales y por verificar.
- No extrapola el indicador de estado de la red primaria al total departamental.

---

## Tecnologías

- **Streamlit** – interfaz web
- **Pandas / NumPy / SciPy** – datos y cálculos de potencia
- **Plotly** – gráficos interactivos

---

## Autores del producto tecnológico

Equipo interdisciplinario de reproducción científica  
Noviembre 2026
