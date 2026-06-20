import seaborn as sns
import matplotlib.pyplot as plt

print('''
Vamos a utilizar el DataSet "tips" para crear un Residplot que muestre los residuos de la Regresión entre el total 
de la cuenta (Total_Bill) y la propina (Tips).
''')

# Cargar el DataSet "tips" de la librería Seaborn
tips = sns.load_dataset('tips')
print(tips)

# Crear un Residplot de los residuos de la propina en función del total de la cuenta
plt.figure(figsize=(8,6))
sns.residplot(x='total_bill',y='tip',data=tips)

# Añadir título y etiquetas
plt.title('Residuos de la Regresión entre Total de la Cuenta y Propina')
plt.xlabel('Total de la Cuenta')
plt.ylabel('Residuos de la Propina')

# Mostrar el gráfico
plt.show()

print('''
"sns.residplot(x='total_bill',y='tip',data=tips)" crea el Residplot con "total_bill" en el eje X y los residuos de 
"tips" en el eje Y.

"Residuos (eje Y)" representan la diferencia entre los valores observados de la propina (tip) y los valores predichos 
por el modelo de Regresión en función del total de la Cuenta (total_bill).

"Eje X" muestra los valores del total de la cuenta.

"Patrón General" esperamos ver una distribución aleatoria en los residuos alrededor de cero sin un patrón discernible.

"Desviaciones ó Patrones Visibles" cualquier patrón, cómo una forma en U ó una dispersión que no sea aleatoria, podría 
indicar "heterocedasticidad" o "no linealidad" en la relación entre "total_bill" y "tips".
''')