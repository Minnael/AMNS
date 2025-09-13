import numpy as np
import matplotlib.pyplot as plt

# número de amostras
M = 10000

# listas para guardar os resultados
resultados = []

for n in range(1, 13):
    # gera M amostras da soma de n variáveis ~ U(0,1)
    X = np.random.rand(M, n).sum(axis=1)

    # estatísticas empíricas
    media = np.mean(X)
    variancia = np.var(X, ddof=1)     # ddof=1 → variância amostral
    segundo_momento = np.mean(X**2)

    resultados.append((n, media, variancia, segundo_momento))

    # -------- PDF empírica (histograma normalizado) --------
    plt.figure(figsize=(8,4))
    plt.hist(X, bins=50, density=True, alpha=0.7, color="steelblue", edgecolor="black")
    plt.title(f"Função Densidade de Probabilidade (fX) - n={n}")
    plt.xlabel("x")
    plt.ylabel("fX(x)")
    plt.grid(True, linestyle=":")
    plt.show()

    # -------- CDF empírica --------
    xs = np.sort(X)
    ys = np.arange(1, M+1) / M
    plt.figure(figsize=(8,4))
    plt.step(xs, ys, where="post", color="darkred")
    plt.title(f"Função de Distribuição Acumulada (FX) - n={n}")
    plt.xlabel("x")
    plt.ylabel("F(x)")
    plt.grid(True, linestyle=":")
    plt.show()

# imprimir tabela de resultados
print("n\tE[X]\t\tVar[X]\t\tE[X^2]")
for n, media, variancia, segundo_momento in resultados:
    print(f"{n}\t{media:.4f}\t{variancia:.4f}\t{segundo_momento:.4f}")
