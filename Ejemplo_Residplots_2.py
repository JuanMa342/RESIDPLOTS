import seaborn as sns
import matplotlib.pyplot as plt

print('''
Los RESIDPLOTS es una función en la librería Seaborn es utilizada para visualizar los residuos de una Regresión. Los Residuos 
son la diferencia entre los valores observados y los valores predichos por el modelo de Regresión.
La visualización de los residuos es útil para diagnosticar la adecuación del modelo de Regresión y detectar patrones que podrían
indicar problemas cómo la "heterocedasticidad", "no linealidad", ó "outliers".

La "heterocedasticidad" es la variación irregular en la dispersión de los errores en un modelo a travéz de los diferentes valores 
de una variable; esto puede indicar que el modelo NO está capturando bien la estructura de los datos.

La "no linealidad" es la relación entre las variables que NO puede ser representada adecuadamente por una línea recta en un gráfico, 
y esto va a hacer que necesitemos modelos más complejos que NO sean lineales para ajustarse mejor a los datos.

Los "outliers" o "valores atípicos" son puntos de los datos que se alejan significativamente del patrón general de nuestros datos, y 
puede que distorcionen el ajuste del modelo y afecten la precisión de nuestras predicciones; Por eso es importante detectarlos y 
tratarlos adecuadamente en el análiis de Datos.
''')

# Importo el DataSet "MPG"
mpg = sns.load_dataset('mpg')

# Ejemplo de Residplot
sns.residplot(data=mpg,x="horsepower",y="mpg")
plt.show()

print('''
En este gráfico lo que vamos a ver es la relación entre los "caballos de fuerza" y el "consumo de combustible"; y acá la presencia de 
patrones estructurados lo que nos sugiere es que una relación lineal podría NO ser la adecuada, es decir acá es muy difícil trazar una línea 
y hay posibles violaciones a los supuestos de la Regresión Lineal ya que probablemente en este gráfico tengamos que trazar una curva.
''')