import pandas as pd

productos = {
    'ID': [101, 102, 103, 104, 105],
    'Nombre': ['Laptop', 'Mouse', 'Teclado', 'Monitor', 'Webcam'],
    'Categoria': ['Computadoras', 'Accesorios', 'Accesorios', 'Computadoras', 'Accesorios'],
    'Precio': [1200, 25, 75, 300, 50],
    'Stock': [15, 50, 30, 10, 25]
}

df_productos = pd.DataFrame(productos)

ventas = {
    "ID": [101, 103, 102, 104, 105],
    "Ventas Totales": [50, 75, 120, 40, 90]
}

df_ventas = pd.DataFrame(ventas)

df_todo = pd.merge(df_productos, df_ventas, on="ID")
print("Combinación entre DataFrame Productos y DataFrame Ventas: \n")
print(f"{df_todo}")

ventas_mayor_stock = df_todo[df_todo["Ventas Totales"] > df_todo["Stock"]]
print("Productos con ventas totales mayores al stock: \n")
print(f"{ventas_mayor_stock}")
