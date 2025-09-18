import pandas as pd

clientes = {
    "ID": ["C001", "C002", "C003", "C004", "C005"],
    "Nombre": ["Ana", "Luis", "Sofia", "Pedro", "Marta"],
    "Ciudad": ["Bogotá", "Medellín", "Bogotá", None, "Medellín"],
    "Edad": [34, None, 28, 45, 31]
}

df_clientes = pd.DataFrame(clientes)

print(f"DataFrame sin cambios: ")
print(df_clientes, "\n")

df_clientes["Ciudad"] = df_clientes["Ciudad"].fillna("Desconocida")

print(f"DataFrame sin NaN en Ciudad: ")
print(df_clientes, "\n")

promedio_edad = df_clientes["Edad"].mean()
df_clientes["Edad"] = df_clientes["Edad"].fillna(promedio_edad)

print(f"DataFrame con NaN en Edad reemplazada por promedio: ")
print(df_clientes, "\n")