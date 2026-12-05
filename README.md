# Ingresos y gastos de los hogares argentinos – ENGHo 2017/2018

Análisis de estadística descriptiva en Python sobre una muestra de 1.000 hogares de la Encuesta Nacional de Gastos de los Hogares (ENGHo) del INDEC.

Trabajo práctico de la materia Laboratorio de Datos, Licenciatura en Economía, Facultad de Ciencias Económicas, UNLP (2026).

## Pregunta

¿Cómo se distribuyen el ingreso y el gasto de los hogares, y qué tan fuerte es la relación entre ambos?

## Datos

- **Fuente:** INDEC, ENGHo 2017/2018 ([bases de datos](https://www.indec.gob.ar/indec/web/Institucional-Indec-BasesDeDatos-4)).
- **Muestra:** 1.000 hogares, corte transversal. Cada fila es un hogar.
- **Archivo:** `analisis_engho.csv` (separador `;`, decimal `,`).

| Variable | Descripción |
|---|---|
| `ID` | Identificador del hogar |
| `GASTO` | Gasto total del hogar, en pesos corrientes de 2017/2018 |
| `INGRESO` | Ingreso total del hogar, en pesos corrientes de 2017/2018 |
| `CANTIDAD DE MIEMBROS` | Personas que integran el hogar |
| `TIPO DE VIVIENDA` | Código de 1 a 4 |

## Qué hace el script

`analisis_engho.py` calcula:

1. **Frecuencias** absolutas, relativas y acumuladas por tipo de vivienda, con gráfico de barras.
2. **Medidas de posición:** media, mediana, moda, cuartiles y percentiles 10 y 90. Incluye un histograma del gasto.
3. **Medidas de dispersión:** rango, rango intercuartílico, varianza, desvío estándar y coeficiente de variación.
4. **Relación entre ingreso y gasto:** covarianza, correlación de Pearson y diagrama de dispersión.

## Resultados principales

| | Gasto | Ingreso |
|---|---|---|
| Media | $33.880 | $41.553 |
| Mediana | $28.225 | $33.667 |
| Rango intercuartílico | $17.577 – $43.146 | $19.562 – $51.315 |
| Coeficiente de variación | 70,0% | 99,6% |

- **Hogares chicos.** El 59,7% de los hogares tiene uno o dos miembros. Los unipersonales son el grupo más frecuente (31,8%). El promedio es de 2,47 personas por hogar.
- **Asimetría a la derecha.** En ingreso y en gasto la media supera a la mediana. Pocos hogares con valores altos tiran el promedio para arriba.
- **El ingreso es más disperso que el gasto.** Su coeficiente de variación es 99,6%, contra 70,0% del gasto.
- **Relación positiva moderada.** La correlación de Pearson entre ingreso y gasto es 0,557. Los hogares con más ingreso tienden a gastar más, pero la relación está lejos de ser perfecta y no implica causalidad.

## Limitaciones

- Los montos están en pesos corrientes de 2017/2018 y no se ajustaron por inflación.
- La base tiene valores atípicos que no se depuraron: un hogar con gasto negativo, tres con ingreso igual a cero y dos con ingresos superiores a $600.000. Esto afecta sobre todo a la media y al desvío del ingreso.
- Es una muestra de 1.000 hogares, sin factores de expansión, así que los resultados describen la muestra y no a la población.

## Cómo correrlo

Requiere Python 3 con `pandas`, `numpy` y `matplotlib`.

```bash
pip install pandas numpy matplotlib
python analisis_engho.py
```

El CSV tiene que estar en la misma carpeta que el script.
