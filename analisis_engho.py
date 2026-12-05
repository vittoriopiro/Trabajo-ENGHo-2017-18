# TP 2 - Laboratorio de Datos 2026 - FCE UNLP
# Estadisticas descriptivas en Python

# ============================================================
# FICHA
# ============================================================
#
# Fuente de los datos: INDEC, ENGHo 2017/2018
# Link de descarga: https://www.indec.gob.ar/indec/web/Institucional-Indec-BasesDeDatos-4
# Periodo: 2017/2018
# Unidad de observacion: cada fila es un hogar.
# Cantidad de observaciones: 1000 hogares (corte transversal).
#
# Diccionario de variables:
#   ID                    numero que identifica al hogar
#   GASTO                 gasto total del hogar, en pesos
#   INGRESO               ingreso total del hogar, en pesos 
#   CANTIDAD DE MIEMBROS  cantidad de personas del hogar
#   TIPO DE VIVIENDA      codigo de 1 a 4 
#                           1 = tipo 1, 2 = tipo 2,
#                           3 = tipo 3, 4 = tipo 4

# ============================================================
# DATOS
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

fuente = "INDEC, ENGHo 2017/2018"
periodo = "2017/2018"

df = pd.read_csv("analisis_engho.csv", sep=";", decimal=",")

df.columns = ["id", "gasto", "ingreso", "miembros", "tipo_vivienda"]

print("----- DATOS -----")
print("shape:", df.shape)
print(df.head())
df.info()

n = df.shape[0]
n_tp1 = 1000
if n == n_tp1:
    print(f"La cantidad de filas coincide con el TP 1: {n}")
else:
    print(f"OJO: la cantidad de filas ({n}) no coincide con el TP 1 ({n_tp1})")

print(df.dtypes)
print()

nota = f"Fuente: {fuente}. n = {n} hogares"

# ============================================================
# FRECUENCIAS
# ============================================================

print("----- FRECUENCIAS -----")
frec_abs = df.groupby("tipo_vivienda")["id"].count()

frec_rel = frec_abs / n

codigos = [1, 2, 3, 4]
frec_abs_acum = []
frec_rel_acum = []
acumulada_abs = 0
acumulada_rel = 0
for codigo in codigos:
    acumulada_abs = acumulada_abs + frec_abs[codigo]
    acumulada_rel = acumulada_rel + frec_rel[codigo]
    frec_abs_acum.append(acumulada_abs)
    frec_rel_acum.append(acumulada_rel)

tabla_frec = pd.DataFrame({
    "tipo_vivienda": codigos,
    "frec_absoluta": list(frec_abs),
    "frec_relativa": list(frec_rel),
    "frec_abs_acumulada": frec_abs_acum,
    "frec_rel_acumulada": frec_rel_acum,
})
print(tabla_frec)

for i in range(len(codigos)):
    print(f"Tipo {codigos[i]}: abs = {frec_abs[codigos[i]]}, rel = {frec_rel[codigos[i]]:.3f}, "
          f"abs acum = {frec_abs_acum[i]}, rel acum = {frec_rel_acum[i]:.3f}")

moda_tipo = codigos[0]
for codigo in codigos:
    if frec_abs[codigo] > frec_abs[moda_tipo]:
        moda_tipo = codigo
print(f"Moda de tipo de vivienda: {moda_tipo} ({frec_abs[moda_tipo]} hogares)")
print()

plt.bar(codigos, frec_abs, color="steelblue")
plt.title(f"Hogares segun tipo de vivienda, {periodo}\n{nota}")
plt.xlabel("Tipo de vivienda (codigo)")
plt.ylabel("Cantidad de hogares")
plt.xticks(codigos)
plt.show()

# ============================================================
# POSICION
# ============================================================

print("----- POSICION -----")

print("Gasto:")
print(df["gasto"].describe())
print("Ingreso:")
print(df["ingreso"].describe())
print("Miembros:")
print(df["miembros"].describe())
print()

variables = ["gasto", "ingreso", "miembros"]
for variable in variables:
    media = df[variable].mean()
    mediana = df[variable].median()
    print(f"{variable}: media = {media:.2f}, mediana = {mediana:.2f}")
print()

for variable in variables:
    q1 = df[variable].quantile(0.25)
    q2 = df[variable].quantile(0.50)
    q3 = df[variable].quantile(0.75)
    p10 = df[variable].quantile(0.10)
    p90 = df[variable].quantile(0.90)
    print(f"{variable}: Q1 = {q1:.2f}, Q2 = {q2:.2f}, Q3 = {q3:.2f}, P10 = {p10:.2f}, P90 = {p90:.2f}")
print()

print("Moda de ingreso:", list(df["ingreso"].mode()))
print("Moda de miembros:", list(df["miembros"].mode()))
print("Moda de gasto: no tiene, ningun valor se repite")
print()

plt.hist(df["gasto"] / 1000, bins=30, color="steelblue")
plt.title(f"Gasto total de los hogares, {periodo}\n{nota}")
plt.xlabel("Gasto total del hogar (miles de pesos)")
plt.ylabel("Cantidad de hogares")
plt.show()

# ============================================================
# DISPERSION
# ============================================================

print("----- DISPERSION -----")
for variable in variables:
    rango = df[variable].max() - df[variable].min()
    ric = df[variable].quantile(0.75) - df[variable].quantile(0.25)
    varianza = df[variable].var()
    desvio = df[variable].std()
    cv = desvio / df[variable].mean() * 100
    print(f"{variable}:")
    print(f"  Rango = {rango:.2f}")
    print(f"  RIC = {ric:.2f}")
    print(f"  Varianza muestral = {varianza:.2f}")
    print(f"  Desvio estandar muestral = {desvio:.2f}")
    print(f"  Coeficiente de variacion = {cv:.2f}%")
print()

# ============================================================
# RELACION
# ============================================================

print("----- RELACION -----")
media_x = df["ingreso"].mean()
media_y = df["gasto"].mean()
covarianza = df["ingreso"].cov(df["gasto"])
correlacion = df["ingreso"].corr(df["gasto"])

print(f"Media de x (ingreso): {media_x:.2f}")
print(f"Media de y (gasto): {media_y:.2f}")
print(f"Covarianza muestral: {covarianza:.2f}")
print(f"Correlacion de Pearson: {correlacion:.4f}")
print()

plt.scatter(df["ingreso"] / 1000, df["gasto"] / 1000, color="steelblue")
plt.title(f"Ingreso y gasto total de los hogares, {periodo}\n{nota}")
plt.xlabel("Ingreso total del hogar (miles de pesos)")
plt.ylabel("Gasto total del hogar (miles de pesos)")
plt.show()

# ============================================================
# CONCLUSIONES
# ============================================================
print("----- CONCLUSIONES -----")

uno_o_dos = df[df["miembros"] <= 2].shape[0] / n * 100
unipersonales = df[df["miembros"] == 1].shape[0] / n * 100
media_miembros = df["miembros"].mean()
print(f"1) Predominan los hogares con pocos habitantes. El {uno_o_dos:.1f}% de los hogares tienen uno o dos miembros")
print(f"   y los unipersonales son los mas frecuentes, con un {unipersonales:.1f}% del total.")
print(f"   Ademas el tamaño promedio es de {media_miembros:.2f} integrantes por hogar.")

mediana_gasto = df["gasto"].median()
mediana_ingreso = df["ingreso"].median()
print(f"2) Los valores elevados de ingreso y gasto influyen en los promedios. El ingreso medio es ${media_x:.2f}")
print(f"   y supera a la mediana de ${mediana_ingreso:.2f}. En el gasto pasa algo parecido: el promedio es ${media_y:.2f}")
print(f"   y la mediana ${mediana_gasto:.2f}. Esto sugiere distribuciones con asimetria hacia los valores altos.")

cv_ingreso = df["ingreso"].std() / media_x * 100
cv_gasto = df["gasto"].std() / media_y * 100
print(f"3) Los ingresos tienen mayor dispersion relativa que los gastos. El coeficiente de variacion del ingreso")
print(f"   es {cv_ingreso:.2f}%, mientras que el del gasto es {cv_gasto:.2f}%. O sea que los ingresos varian mas")
print("   respecto de su promedio que los gastos.")

q1_ingreso = df["ingreso"].quantile(0.25)
q3_ingreso = df["ingreso"].quantile(0.75)
q1_gasto = df["gasto"].quantile(0.25)
q3_gasto = df["gasto"].quantile(0.75)
print(f"4) La mitad central de los hogares tiene diferencias importantes en ingresos y gastos. El 50% central de los")
print(f"   ingresos esta entre ${q1_ingreso:.2f} y ${q3_ingreso:.2f}, y el de los gastos entre ${q1_gasto:.2f} y ${q3_gasto:.2f}.")
print(f"   Los rangos intercuartilicos son ${q3_ingreso - q1_ingreso:.2f} y ${q3_gasto - q1_gasto:.2f} respectivamente.")

print(f"5) Hay una relacion lineal positiva moderada entre ingreso y gasto. La correlacion de Pearson es {correlacion:.3f}.")
print("   Los hogares con mas ingresos tienden a gastar mas, pero la relacion no es perfecta")
print("   y no permite decir que haya causalidad.")
