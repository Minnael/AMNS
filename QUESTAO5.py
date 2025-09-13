import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# DEFINIÇÃO DAS AMOSTRAS
np.random.seed(42)
N = 5000
X = np.random.randn(N)  # NORMAL(0,1)
Y = np.random.randn(N)  # NORMAL(0,1), INDEPENDENTE DE X

a = 1
b_vals = [-10, -1, -0.1, 0, 0.1, 1, 10]
C_vals = [0, 5]

# DEFINIÇÃO DOS RESULTADOS
resultados = []

for C in C_vals:
    for b in b_vals:
        Z = a*X + b*Y + C

        # Empíricos
        cov_XY = np.cov(X, Y, ddof=0)[0,1]
        cov_XZ = np.cov(X, Z, ddof=0)[0,1]
        Ez = np.mean(Z)
        Varz = np.var(Z, ddof=0)

        # Teóricos:
        # Cov(X,Y) = 0 (independentes)
        cov_XY_teo = 0
        cov_XZ_teo = a*np.var(X)  # b*Cov(X,Y)=0
        Ez_teo = C  # E[X]=E[Y]=0
        Varz_teo = a**2*np.var(X) + b**2*np.var(Y)  # independentes

        resultados.append([b, C, cov_XY, cov_XY_teo, cov_XZ, cov_XZ_teo, Ez, Ez_teo, Varz, Varz_teo])

# COMPARA
tabela = pd.DataFrame(resultados, columns=[
    "b", "C", 
    "Cov(X,Y) emp", "Cov(X,Y) teo", 
    "Cov(X,Z) emp", "Cov(X,Z) teo", 
    "E[Z] emp", "E[Z] teo", 
    "Var(Z) emp", "Var(Z) teo"
])

print(tabela)

# X VS Z
fig, axs = plt.subplots(len(C_vals), len(b_vals), figsize=(20, 6), sharex=True, sharey=True)

for i, C in enumerate(C_vals):
    for j, b in enumerate(b_vals):
        Z = a*X + b*Y + C
        axs[i,j].scatter(X, Z, alpha=0.3, s=10, color="blue")
        axs[i,j].set_title(f"C={C}, b={b}")
        axs[i,j].set_xlabel("X")
        axs[i,j].set_ylabel("Z")

plt.tight_layout()
plt.show()
