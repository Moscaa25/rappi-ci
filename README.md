# Rappi Competitive Intelligence System

## Descripción
Sistema de recolección y análisis de datos competitivos para Rappi vs Uber Eats y DiDi Food en CDMX. Desarrollado como caso técnico para el rol de AI Engineer I en Rappi.

## Stack tecnológico
- Python 3.14
- pandas, matplotlib, seaborn, requests, jupyter

## Estructura del proyecto
- /scraper/collector.py → script de recolección de datos (API + Plan B manual)
- /data/raw/ → datos crudos recolectados (CSV)
- /data/processed/ → gráficos generados
- /analysis/ → notebook de análisis e insights
- /report/ → informe final

## Cómo ejecutar
1. Instalar dependencias:
   `pip install requests pandas matplotlib seaborn jupyter openpyxl`
2. Recolectar datos:
   `python scraper/collector.py`
3. Abrir análisis:
   `python -m jupyter notebook`
   Navegar a analysis/insights_competitivos_rappi.ipynb

## Scope
- **Plataformas:** Rappi, Uber Eats, DiDi Food
- **Zonas:** Polanco (premium), Roma Norte (media-alta), Iztapalapa (periférica)
- **Productos:** Big Mac, Coca-Cola 500ml, Papas fritas, Combo Grande
- **Métricas:** Delivery fee, service fee, tiempo de entrega, precio final
- **Registros recolectados:** 36 registros reales observados directamente en las apps

## Approach de recolección
El sistema intentó recolección automática vía API no oficial en las 3 zonas. Los servidores de Rappi y Uber Eats bloquearon las solicitudes por SSL y autenticación. El sistema activó automáticamente el Plan B: recolección manual estructurada con datos reales observados directamente en las apps el 01 de Abril de 2026 en horario de almuerzo (~1pm).

## Hallazgos principales
- Rappi ofrece tarifa plana de $397 MXN en órdenes grandes independientemente de la zona
- Uber Eats es el más caro en órdenes grandes con variabilidad geográfica significativa
- Rappi tiene desventaja en tiempo de entrega en zonas periféricas (49 min vs 27 min Uber Eats)
- DiDi Food cobra precios de productos más altos en algunas zonas

## Limitaciones conocidas
- APIs bloqueadas por SSL y autenticación — datos recolectados manualmente
- Datos capturados en ventana de tiempo específica (almuerzo ~1pm, 01/04/2026)
- 3 zonas cubiertas de CDMX — no representa la totalidad del mercado
- Rate limiting aplicado para uso ético de los servidores

## Próximos pasos
- Implementar proxies rotativos con Playwright para automatización a escala
- Agregar dimensión horaria (mañana, mediodía, noche)
- Ampliar a más zonas y verticales (retail, farmacia)
- Consultar con Legal antes de implementar en producción