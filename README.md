# Proyecto Eléctrico — Sistema de Análisis y Predicción de Series de Tiempo (Versión Robustecida para II Proyecto del curso IE0435)

**Estudiante Original:** Erick Vargas Monge (C08215)  
**Actualización, Robustez y Optimización de Datos (2026):** Juan Chacón Bermúdez (C32009)  
**Curso:** Proyecto II — Prof. Marvin Coto Jiménez  

---

## 1. Contextualización del desarrollo

Este repositorio contiene la evolución y optimización de un sistema automático para el análisis y predicción de la demanda energética nacional (MW) suministrada por el operador de la red (**CENCE**). Tomado desde el Proyecto Eléctrico del estudiante Erick Vargas, con el fin de implementar nuevas herramientas de robuztes como lo son: * Detección y corrección de anomalías. * Predicción de datos con árboles de regresión. 

### Punto de partida del proyecto
El proyecto original implementaba un agente de Inteligencia Artificial local capaz de interactuar con datos históricos mediante lenguaje natural. Sin embargo, al intentar escalar el sistema para operar en entornos de producción en el ciclo actual (**año 2026**), el pipeline original heredó vulnerabilidades críticas ante datos del mundo real (baches de red, datos faltantes, anomalías por ruido térmico o fallas de telemetría).

La presente versión introduce un **Pipeline de Ingeniería de Datos Robustecido**, el cual dota al sistema de autonomía, inmunidad analítica y alta precisión predictiva a través de modelos estadísticos y no supervisados complementarios.

---

## 2. Herramientas e inmunidad de datos implementadas (UPDATE 2026)

* **Escudo de inmunidad operativa (Anti-NaN):** Al descargar ventanas de tiempo en vivo del ciclo 2026, el operador suele publicar registros vacíos o no consolidados (`NaN`). Se programó un filtro adaptativo mediante la instrucción `df.dropna(subset=['MW'])` que descarta las filas corruptas de forma automática, evitando el colapso de las matrices matemáticas del regresor.
* **Filtro inteligente de anomalías (Isolation Forest):** Se integró un algoritmo de aprendizaje no supervisado que evaluó el espacio dimensional de la demanda en función del tiempo. Se consigue aislar con éxito **352 anomalías críticas** (picos de consumo fuera de norma), corrigiendo el set de datos antes del entrenamiento.
* **Predicción flexible (Árboles de Regresión):** Se incorporó el modelo `DecisionTreeRegressor(max_depth=8)` acoplado para características temporales (Hora, Día, Mes, Fin de Semana), logrando métricas de rendimiento excelentes respecto a lo esperado:
  * **$R^2$ Score en Set de Entrenamiento:** **93.78 %**
  * **$R^2$ Score en Set de Prueba (Validación):** **93.12 %**
* **Dinamización del extractor (`obtencion_Datos.py`):** Se eliminó el código rígido (*hardcoded*) del extractor. Ahora permite descargas incrementales de cualquier rango de fechas del 2026, interactúa de forma segura mediante unificación histórica (`os.path.exists`) y elimina duplicados por estampa de tiempo de manera transparente.

---

## 3. Funcionamiento del Agente Local

El sistema se basa en el enfoque de agentes analíticos descrito por *Mauro Di Pietro*, donde un modelo de lenguaje local (**Qwen 2.5: 7B**) actúa como planificador central, decidiendo qué herramienta externa de Python ejecutar para responder una petición en lenguaje natural.

### Matriz de Herramientas del Sistema

| Herramienta | Función Técnica |
| :--- | :--- |
| **`code_exec`** | Ejecuta código Python dinámico sobre el dataframe cargado en memoria. |
| **`plot_data`** | Genera gráficos avanzados (tendencias, días específicos, comparaciones analíticas). |
| **`predict_data`**| Produce proyecciones de carga (1–3 días) usando **Prophet**, **ARIMA** o el nuevo **Árbol de Regresión**. |
| **`final_answer`**| Consolida los datos técnicos y entrega la respuesta final explicativa en lenguaje natural. |

---

## 4. Estructura del Proyecto

```text
Proyecto-Electrico/
│
├── main.py                     # Agente principal interactivo (Ollama)
├── main2.py                    # Variante enfocada en datos del ICE / CENCE
├── system_Mauro.py             # Adaptación del framework de agentes de Mauro Di Pietro
│
├── obtencion_Datos.py          # NUEVO: Descarga dinámica 2026 con unificación histórica
├── modelos_robustos.py         # NUEVO: Entrenamiento, Isolation Forest y Árbol de Regresión 
├── revisión_Datos.py           # Validación estadística del dataset
├── env_prueba.py               # Verificación rápida del entorno virtual
│
├── datos_limpios.csv           # Dataset histórico unificado, curado y libre de ruidos/NaNs
├── modelo_consumo_electrico.pkl# NUEVO: Cerebro binario serializado del árbol de decisión
│
├── predicciones/
│   ├── Pruebas/
│   │   ├── DatosReales/        # Datos reales para curvas de evaluación
│   │   ├── Pred_ARIMA_*.csv    # Predicciones generadas por ARIMA
│   │   ├── Pred_Prophet_*.csv  # Predicciones generadas por Prophet
│   │   └── ErrorPredic.py      # Script de métricas de error (MAE, RMSE, MAPE)
│
├── archivos/
│   └── ProyectoElectrico_PrediccionEnTiempoReal.pdf # Enunciado formal del Prof. Marvin Coto
│
├── .gitignore                  # NUEVO: Filtro para evitar subir el 'env' o archivos basura
├── requirements.txt            # Dependencias del proyecto
└── README.md                   # Documentación técnica del sistema

```
---

## 5. Requisitos del Sistema
Python 3.11+

Ollama (Servidor local de LLMs instalado y corriendo): Descargar Ollama

Sistema Operativo: Windows / Linux / macOS

---

## 6. Instalación y guía de uso rápido
Paso 1: Clonar e ingresar al repositorio
PowerShell
git clone [https://github.com/TU_USUARIO/TU_REPOSITORIO_NUEVO.git](https://github.com/TU_USUARIO/TU_REPOSITORIO_NUEVO.git)
cd Proyecto-Electrico
Paso 2: Crear y activar el ambiente virtual (env)
PowerShell
# Crear el entorno
python -m venv env

# Activar en Windows (PowerShell)
.\env\Scripts\Activate.ps1

# Activar en Linux/macOS
source env/bin/activate
Nota si usas Windows: Si la consola te da un error de permisos al activar, ejecuta primero: Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass.

Paso 3: Instalar dependencias científicas
PowerShell
pip install -r requirements.txt
Paso 4: Ejecutar el Flujo de Producción
Actualizar el set de datos (Ciclo 2026):
Descarga las lecturas del operador y aplica el escudo protector anti-nulos.

PowerShell
python obtencion_Datos.py
Entrenar la Inteligencia Robusta:
Filtra las 352 anomalías con Isolation Forest y calibra el Árbol de Regresión (~93% de precisión), exportando el archivo .pkl.

PowerShell
python modelos_robustos.py
Lanzar el Agente de Consulta:
Asegúrate de tener Ollama corriendo en tu máquina (ollama run qwen2.5:7b) e inicia la interfaz interactiva en lenguaje natural:

PowerShell
python main.py

---

## 7. Oportunidades de Desarrollo Futuro
Migrar el árbol de decisión individual hacia arquitecturas de Random Forest para elevar la estabilidad del sistema predictivo por encima del 95% de precisión.
ección de Características Climáticas: Integrar variables exógenas como temperatura promedio diaria y humedad relativa mediante APIs meteorológicas para predecir picos de demanda eléctrica estivales asociados aluso de climatización.
