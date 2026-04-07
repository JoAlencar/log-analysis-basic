import pandas as pd

# Carregar dados
df = pd.read_csv("logs.csv")

# Contar acessos por IP
acessos = df["ip"].value_counts()

print("Acessos por IP:")
print(acessos)

# Filtrar erros
erros = df[df["status"] != 200]

print("\nRegistros com erro:")
print(erros)

# 🔥 NOVA PARTE (adicione aqui)
print("\nIP com mais acessos:")
print(acessos.idxmax())