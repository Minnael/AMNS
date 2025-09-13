import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# GERANDO AMOSTRAS DA NORMAL [0, 1]
np.random.seed(42)  
X = np.random.randn(10000)

# 2. HISTOGRAMAS 10, 100, 1000, 10000
fig, axs = plt.subplots(2, 2, figsize=(12, 8))
sizes = [10, 100, 1000, 10000]

for ax, n in zip(axs.ravel(), sizes):
    ax.hist(X[:n], bins=30, density=True, alpha=0.7, color="skyblue", edgecolor="black")
    ax.set_title(f"Histograma com n = {n}")
    ax.set_xlabel("Valor")
    ax.set_ylabel("Densidade")

plt.tight_layout()
plt.show()

# MÉDIA E VARIANCIA ACUMULADAS
media_acumulada = np.cumsum(X) / np.arange(1, len(X) + 1)
variancia_acumulada = [
    np.var(X[:i], ddof=0) for i in range(1, len(X) + 1)
]

# MEDIA ACUMULADA
plt.figure(figsize=(10,5))
plt.plot(media_acumulada, label="Média acumulada")
plt.axhline(0, color="red", linestyle="--", label="Média teórica (0)")
plt.xlabel("n")
plt.ylabel("Média")
plt.legend()
plt.title("Convergência da Média Amostral")
plt.show()

# VARIANCIA ACUMULADA
plt.figure(figsize=(10,5))
plt.plot(variancia_acumulada, label="Variância acumulada")
plt.axhline(1, color="red", linestyle="--", label="Variância teórica (1)")
plt.xlabel("n")
plt.ylabel("Variância")
plt.legend()
plt.title("Convergência da Variância Amostral")
plt.show()

# TABELA PARA QUE EU POSSA COMPARAR
resultados = []
for n in sizes:
    media = np.mean(X[:n])
    var = np.var(X[:n], ddof=0)
    resultados.append([n, media, var, 0, 1])  

tabela = pd.DataFrame(resultados, columns=["n", "Média empírica", "Var empírica", "Média teórica", "Var teórica"])
print(tabela)
