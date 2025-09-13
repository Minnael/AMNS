import numpy as np
import matplotlib.pyplot as plt

M = 1000

# PARÂMETROS A E B
a_vals = [0, 0.5, 1, 2]
b_vals = [-1, 0, 1, 2, 4]

# ESTATÍSTICAS TEÓRICAS DE X
EX = 0.5
EX2 = 1/3
VarX = 1/12
sigmaX = np.sqrt(VarX)

resultados = []

for a in a_vals:
    for b in b_vals:
        X = np.random.rand(M)
        Y = a * (X**2) + b

        # ESTATÍSTICAS EMPÍRICAS
        EY = np.mean(Y)
        EY2 = np.mean(Y**2)
        VarY = np.var(Y, ddof=1)
        sigmaY = np.sqrt(VarY)

        # COVARIÂNCIA E CORRELAÇÃO
        covXY = np.cov(X, Y, ddof=1)[0,1]
        corrXY = np.corrcoef(X, Y)[0,1]

        resultados.append((a, b, EY, EY2, VarY, sigmaY, covXY, corrXY))

        # HISTOGRAMA F(Y)
        plt.figure(figsize=(7,4))
        plt.hist(Y, bins=40, density=True, color="steelblue", edgecolor="black", alpha=0.7)
        plt.title(f"Histograma f(Y), a={a}, b={b}")
        plt.xlabel("y")
        plt.ylabel("fY(y)")
        plt.grid(True, linestyle=":")
        plt.show()





# IMPRESSÃO DOS RESULTADOS EM FORMATO TABULAR
print("\n" + "="*90)
print("RESULTADOS DA ANÁLISE ESTATÍSTICA")
print("="*90)
print(f"{'a':>4} {'b':>4} {'E[Y]':>10} {'E[Y²]':>10} {'Var[Y]':>10} {'σ(Y)':>10} {'Cov(X,Y)':>10} {'Corr(X,Y)':>10}")
print("-"*90)

for a, b, EY, EY2, VarY, sigmaY, covXY, corrXY in resultados:
    print(f"{a:>4} {b:>4} {EY:>10.4f} {EY2:>10.4f} {VarY:>10.4f} {sigmaY:>10.4f} {covXY:>10.4f} {corrXY:>10.4f}")

print("-"*90)
