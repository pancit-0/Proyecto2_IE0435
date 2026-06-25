import pandas as pd
import numpy as np
import joblib
from sklearn.ensemble import IsolationForest
from sklearn.tree import DecisionTreeRegressor
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt

print("Cargando datos correctamente...")
df = pd.read_csv('datos_limpios.csv')
df = df.dropna(subset=['MW']) # Eliminar filas con valores NaN en la columna 'MW'
df['fechaHora'] = pd.to_datetime(df['fechaHora'])

print("Generando variables de tiempo...")
df['Hora'] = df['fechaHora'].dt.hour
df['Dia_semana'] = df['fechaHora'].dt.dayofweek
df['Mes'] = df['fechaHora'].dt.month
df['Es_Fin_De_Semana'] = df['Dia_semana'].apply(lambda x: 1 if x >= 5 else 0) 

print("Buscando anomalías en el consumo (MW)...")
iso_forest = IsolationForest(contamination=0.01, random_state=42)
df['anomaly'] = iso_forest.fit_predict(df[['MW', 'Hora']])

data_normally = df[df['anomaly'] == 1]
anomalies = df[df['anomaly'] == -1]

print(f"Análisis completado.")
print(f"Total de registros: {len(df)}")
print(f"Registros normales: {len(data_normally)}")
print(f"Anomalías detectadas: {len(anomalies)}")


print("\nEntrenando modelo de regresión robusta...")

X = data_normally[['Hora', 'Dia_semana', 'Mes', 'Es_Fin_De_Semana']]
y = data_normally['MW']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = DecisionTreeRegressor(max_depth=8, random_state=42)
model.fit(X_train, y_train)

score_train = model.score(X_test, y_test) * 100
score_test = model.score(X_train, y_train) * 100

print(f"R^2 score on test set: {score_train:.2f}%")
print(f"R^2 score on training set: {score_test:.2f}%")

print("\nGuardando modelo para el agente local...")
joblib.dump(model, 'modelo_consumo_electrico.pkl')
print("Modelo guardado correctamente.")

print("\nGenerando gráficos de rendimiento...")
plt.figure(figsize=(12, 6))

show_graphs = df.head(500).copy()
show_normally = show_graphs[show_graphs['anomaly'] == 1]
show_anomalies = show_graphs[show_graphs['anomaly'] == -1]

plt.plot(show_graphs['fechaHora'], show_graphs['MW'], label='Consumo Real (MW)', color='teal', alpha=0.6)
plt.scatter(show_anomalies['fechaHora'], show_anomalies['MW'], color='red', label='Anomalías Detectadas', zorder=5)

X_show = show_graphs[['Hora', 'Dia_semana', 'Mes', 'Es_Fin_De_Semana']]
show_graphs['MW_Predicho'] = model.predict(X_show)
plt.plot(show_graphs['fechaHora'], show_graphs['MW_Predicho'], label='Predicción del Árbol', color='darkorange', linestyle='--')

plt.title('Detección de Anomalías y Predicción del Consumo Eléctrico')
plt.xlabel('Fecha y Hora')
plt.ylabel('Consumo (MW)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig('grafico_anomalias_predicciones.png')
print("Gráfico guardado correctamente")
plt.show()