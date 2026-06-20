import seaborn as sns
import matplotlib.pyplot as plt

print('''
Vamos a personalizar el Residplote y añadir más parámetros para un análisis más detallado.
''')

# Cargar el DataSet "tips" de la librería Seaborn
tips = sns.load_dataset('tips')
print(tips)

# Crear un Residplot avanzado con personalización adicional
plt.figure(figsize=(8,6))
sns.residplot(x='total_bill',y='tip',data=tips,lowess=True,scatter_kws={'alpha':0.5},line_kws={'color':'red','lw':2})

# Añadir título y etiquetas
plt.title('Residuos de la Regresión entre Total de la Cuenta y Propina (Suavizado Lowess)')
plt.xlabel('Total de la Cuenta')
plt.ylabel('Residuos de la Propina')

# Mostrar el gráfico
plt.show()

print('''
"lowess=True" aplica un Suavizado Local (Lowess) a los residuos.

"scatter_kws={'alpha':0.5}" personaliza los puntos de dispersión (transparencia).

"line_kws={'color':'red','lw':2)}" personaliza la línea de suavizado (color y ancho).

"Suavizado Lowess" la línea roja muestra el suavizado local de los residuos, lo que ayuda a identificar 
patrones generales en los datos.

"Puntos de Dispersión" indican la dispersión de los Residuos alrededor del suavizado.

"Transparencia de puntos" un valor bajo transparencia (alpha) permite ver mejor la densidad de los 
residuos.

"Línea Roja (opcional)" ayuda a visualizar la tendencia general de los residuos.

"Ajuste de ancho de línea (bw)" controla el grosor de la línea roja para destacarla claramente.


Conclusiones:
Los Residplots son heramientas poderosas para diagnosticar la calidad del ajuste de una modelo de Regresión.
Patrón Aleatorio: indica que el Modelo puede estar capturando bien la relación entre las variables.
Patrón No Aleatorio: sugiere posibles problemas cómo "heterocedasticidad", "no linealidad" ó la presencia de 
"outliers", que pueden requerir ajustes adicionales en el modelo ó en los datos antes de realizar conclusiones 
significativas.
Interpretar estos gráficos te ayuda a comprender mejor cómo se comportan los Residuos en relación con las variables 
predictoras y a identificar posibles mejoras en el modelo de Regresión.
''')