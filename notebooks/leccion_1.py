import pandas as pd
# clase 1 Aprender a manejar una peque;a dataframe
datos = {
    'Producto': ['Laptop Pro', 'Monitor 4K', 'Teclado Mecánico', 'Mouse Gamer', 'Memoria RAM'],
    'Precio_USD': [1200, 350, 80, 50, 110],
    'Stock': [5, 10, 15, 25, 8],
    'Categoria': ['Hardware', 'Periféricos', 'Periféricos', 'Periféricos', 'Hardware']
}

df = pd.DataFrame(datos)

print("--- Vista rapida de los datos ---")
print(df.head()) # muestra las primeras filas

print("--- Estadistica basicas ---")
print(df.describe()) # muestra la media, el mmax

print("--- Filtrado: productos con stock menor a 10 ---")
bajo_stock = df[df['Stock'] < 10]
print(bajo_stock)

print("---Valor_Inventario---")
df['Valor_Inventario'] = df['Precio_USD'] * df['Stock']
print("\n--- Tabla con valor de Inventario---")
print(df)

# clase 2 Agrupaciones y resumenes (groupby)

print("\n" + "="*30)
print("REPORTE POR CATEGORIA")
print("="*30)

# agrupar por categorias y sumar el valor_inventario.
reporte_categoria = df.groupby('Categoria')['Valor_Inventario'].sum()

print(reporte_categoria)

# buscar o ver el producto mas caro que tengamos en la db
producto_top = df.loc[df['Precio_USD'].idxmax()]

print(f"\nProducto estrella: {producto_top['Producto']}(${producto_top['Precio_USD']})")

# actividad de aprendisaje

# buscar el promedio
print("\n" + "="*30)
print("REPORTE POR PROMEDIO")
print("="*30)

reporte_promedio = df.groupby('Categoria')['Valor_Inventario'].mean()

print(reporte_promedio)