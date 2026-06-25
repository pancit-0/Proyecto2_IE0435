import requests #solicitudes HTTP
import pandas as pd
from datetime import datetime, timedelta #maneja fechas
from io import StringIO #leer archivos csv
import os #maneja archivos y directorios

# Parámetros base
url_base = "https://apps.grupoice.com/CenceWeb/data/sen/csv/DemandaMW" #las urls empiezan igual por que es ir iterando
intervalo = 15 #se toman cada 15 minutos

# Rango de fechas
fecha_inicio = datetime(2026, 6, 1)  # Cambiar fecha inicial
fecha_fin = datetime(2026, 6, 24)     # Cambiar fecha final

dfs = [] #lista vacia

# Iterar día por día
fecha = fecha_inicio #formato de fecha YYYYMMDD
while fecha <= fecha_fin:
    inicio = fecha.strftime("%Y%m%d")
    fin = fecha.strftime("%Y%m%d")

    url = f"{url_base}?intervalo={intervalo}&inicio={inicio}&fin={fin}"
    print(f"Descargando: {url}") #Se descarga y se construye la direccion
    
    try:
        r = requests.get(url) #se descarga en modo texto
        if r.status_code == 200 and len(r.text) > 50:  # asegurar que trajo datos
            df = pd.read_csv(StringIO(r.text))
            dfs.append(df) #se guardan los datos y si estan vacio se avisa
        else:
            print(f"Error: No se encontraron datos para {inicio}")
    except Exception as e:
        print(f"Error al descargar datos para {inicio}: {e}")
    
    fecha += timedelta(days=1) #siguiente día

# Unir todos los días en un dataset
if dfs:
    df_nuevos = pd.concat(dfs, ignore_index=True)
    archivo_destino = "datos_limpios.csv"
    if os.path.exists(archivo_destino):
        print("\nLeyendo el histórico de datos...")
        df_historico = pd.read_csv(archivo_destino)
        df_final = pd.concat([df_historico, df_nuevos], ignore_index=True)
    else: 
        print("\nNo se encontró un archivo histórico. Creando uno nuevo...")
        df_final = df_nuevos
    
    df_final = df_final.drop_duplicates(subset=['fechaHora'], keep='last') #elimina duplicados

    df_final.to_csv(archivo_destino, index=False)
    print(f"\nDatos guardados correctamente en {archivo_destino}.")
else:
    print("\nNo se descargaron datos nuevos.")