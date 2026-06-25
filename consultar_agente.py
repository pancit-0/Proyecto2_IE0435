import pandas as pd
import joblib
from datetime import datetime

try:
    # Cargar el modelo previamente entrenado
    model = joblib.load('modelo_consumo_electrico.pkl')
    print("Modelo cargado correctamente.")
except FileNotFoundError:
    print("Error: No se encontró el archivo del modelo.")
except Exception as e:
    print(f"Error al cargar el modelo: {e}")
    exit()

print("-" * 65)
print("Bienvenido al sistema de consulta de consumo eléctrico.")
print("Ingrese los datos para estimar la demanda nacional en MW.")
print("-" * 65)

try:
    # Solicitar al usuario que inputs
    fecha_hora_input = input("Ingrese la fecha y hora (formato: YYYY-MM-DD HH:MM): ")
    fecha_hora = datetime.strptime(fecha_hora_input, '%Y-%m-%d %H:%M')

    # Generar las variables de tiempo necesarias para la predicción
    hora = fecha_hora.hour
    dia_semana = fecha_hora.weekday()
    mes = fecha_hora.month
    es_fin_de_semana = 1 if dia_semana >= 5 else 0

    # Crear un DataFrame con los datos ingresados
    input_data = pd.DataFrame({
        'Hora': [hora],
        'Dia_semana': [dia_semana],
        'Mes': [mes],
        'Es_Fin_De_Semana': [es_fin_de_semana]
    })

    # Realizar la predicción utilizando el modelo cargado
    prediccion_mw = model.predict(input_data)[0]

    dias_semana_dict = {
        0: 'Lunes',
        1: 'Martes',
        2: 'Miércoles',
        3: 'Jueves',
        4: 'Viernes',
        5: 'Sábado',
        6: 'Domingo'
    }
    
    print("\n" + "=" * 50)
    print(f"Predicción de demanda eléctrica para {fecha_hora.strftime('%Y-%m-%d %H:%M')} ({dias_semana_dict[dia_semana]})")
    print(f"Demanda estimada: {prediccion_mw:.2f} MW")
    print("=" * 50 + "\n")

except Exception as e:
    print(f"Error al procesar la entrada: {e}")
    print("Asegúrese de ingresar la fecha y hora en el formato correcto: YYYY-MM-DD HH:MM")
