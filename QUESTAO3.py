import numpy as np
import matplotlib.pyplot as plt

M = 10000
lmbda = 2.0
U = np.random.rand(M) 
X = -np.log(U) / lmbda # TRANSFORMAÇÃO INVERSA -> VARIÁVEL EXPONENCIAL

# ESTATTISTICAS EMPIRICAS
media = np.mean(X)
variancia = np.var(X, ddof=1)

# ESTATTISTICAS TEORICASA
media_teo = 1/lmbda
variancia_teo = 1/(lmbda**2)

print("Resultados:")
print(f"E[X] empírico = {media:.4f}, teórico = {media_teo:.4f}")
print(f"Var[X] empírico = {variancia:.4f}, teórico = {variancia_teo:.4f}")




plt.figure(figsize=(8,4))
plt.hist(X, bins=50, density=True, alpha=0.7, color="steelblue", edgecolor="black", label="PDF empírica")

xs = np.linspace(0, np.max(X), 200)
pdf = lmbda * np.exp(-lmbda * xs)
plt.plot(xs, pdf, "r-", lw=2, label="PDF teórica")

plt.title(f"Distribuição Exponencial (λ={lmbda})")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.legend()
plt.grid(True, linestyle=":")
plt.show()

xs_sorted = np.sort(X)
ys_emp = np.arange(1, M+1) / M
plt.figure(figsize=(8,4))
plt.step(xs_sorted, ys_emp, where="post", color="darkblue", label="CDF empírica")

cdf = 1 - np.exp(-lmbda * xs)
plt.plot(xs, cdf, "r--", lw=2, label="CDF teórica")

plt.title(f"Função de Distribuição (CDF) Exponencial (λ={lmbda})")
plt.xlabel("x")
plt.ylabel("F(x)")
plt.legend()
plt.grid(True, linestyle=":")
plt.show()
