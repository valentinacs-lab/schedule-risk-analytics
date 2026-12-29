# Schedule Risk Analytics

> **¿Cuándo termina realmente el proyecto? Riesgo de cronograma con simulación Monte Carlo**
> ⚠️ **Proyecto de portafolio demostrativo.** Todos los datos son **sintéticos** (generados con `data/generate_data.py`, semilla fija). No hay clientes, pacientes, casos ni empresas reales.

![Dashboard](dashboard/schedule_risk_dashboard.png)

## Problema de negocio
Un proyecto de montaje industrial compromete un plazo sumando las duraciones más probables, sin considerar la incertidumbre. El objetivo es estimar la probabilidad real de cumplirlo, definir un plazo defendible y detectar qué paquete de trabajo domina el riesgo.

## Datos y origen
8 paquetes de trabajo de un proyecto **ficticio**, con estimaciones de tres puntos (optimista, más probable, pesimista) en `data/paquetes.csv`. Las estimaciones son **supuestos** declarados en `generate_data.py`; no provienen de ningún proyecto real.

## Herramientas y metodología
Python (pandas, numpy, matplotlib), SQL (sqlite) para verificar el plazo planificado y medidas DAX para Power BI. Simulación Monte Carlo de 10.000 escenarios con distribución triangular, fases en serie y paquetes de una misma fase en paralelo; sensibilidad como correlación entre cada paquete y la duración total.

## Hallazgos
- Plazo planificado (suma de valores más probables): 124 días.
- Probabilidad de cumplirlo: 2%; mediana (P50) de 145 días y P80 de 155 días, +25% sobre el plan.
- Equipos principales domina el riesgo (correlación de 0,76 con el plazo total); montaje mecánico es el segundo (0,42).
- Refractario, montaje eléctrico y estructura casi no afectan el plazo porque están en paralelo con equipos principales.

## Recomendaciones
1. Comprometer el P80 (155 días) en lugar de la suma de valores más probables.
2. Adelantar la compra y el seguimiento de equipos principales.
3. Plan de contingencia para el montaje mecánico.

## Límites
- Paquetes independientes y distribución triangular: simplificaciones habituales que subestiman el riesgo si hay correlación entre paquetes.
- Datos sintéticos: el objetivo es demostrar el método, no estimar un proyecto real.

## Estructura
```
data/        estimaciones de 3 puntos (sintéticas)
analysis/    analysis.py (Monte Carlo) + resultados
sql/         consulta de verificación
powerbi/     medidas DAX
dashboard/   build_dashboard.py + style.py + PNG
```

## Cómo reproducirlo
```bash
pip install -r requirements.txt
python data/generate_data.py
python analysis/analysis.py
python dashboard/build_dashboard.py
```
El análisis incluye una verificación cruzada (pandas contra SQL) y medidas DAX listas para Power BI en `powerbi/`.

*Autora: Valentina Castelar Saavedra · [LinkedIn](https://www.linkedin.com/in/valecastelarsaavedra/)*
