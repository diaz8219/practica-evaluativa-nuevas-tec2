import pandas as pd

productos = {
    'ID': [101, 102, 103, 104, 105],
    'Nombre': ['Laptop', 'Mouse', 'Teclado', 'Monitor', 'Webcam'],
    'Categoria': ['Computadoras', 'Accesorios', 'Accesorios', 'Computadoras', 'Accesorios'],
    'Precio': [1200, 25, 75, 300, 50],
    'Stock': [15, 50, 30, 10, 25]
}

df_productos = pd.DataFrame(productos)

print("DataFrame sin filtros: ")
print(df_productos, "\n")

print("--------- ESTADISTICA GENERAL --------- \n")

print("Primeras 3 filas:")
print(df_productos.head(3), "\n")

print("Info general:")
print(df_productos.info(verbose=True, show_counts=True), "\n")

print("Estadísticas descriptivas:")
print(df_productos.describe(), "\n")

print("--------- FILTRADO DE DATOS --------- \n")

precio_mayor_100 = df_productos[df_productos['Precio'] > 100]
print("Productos con un precio mayor a $100:")
print(precio_mayor_100, "\n")

prod_no_acc = df_productos[df_productos["Categoria"] != "Accesorios"][["Nombre", "Categoria"]]
print("Nombre y categoría de los productos que no sean Accesorios:")
print(prod_no_acc, "\n")

prod_entre_50_150 = df_productos[df_productos['Precio'].between(50, 150)]
print("Productos con un precio entre $50 y $150:")
print(prod_entre_50_150, "\n")

print("--------- CALCULO DE DATOS --------- \n")

prom_categoria = df_productos.groupby("Categoria")["Precio"].mean()
print("Precio promedio por categoría:")
print(prom_categoria, "\n")

total_stock = df_productos.groupby("Categoria")["Stock"].sum()
print("Total de productos en stock:")
print(total_stock, "\n")

minmax_categ = df_productos[df_productos["Categoria"] == "Computadoras"]["Precio"].agg(["min", "max"])
print("Precio mínimo y máximo en la categoría Computadoras:")
print(minmax_categ, "\n")