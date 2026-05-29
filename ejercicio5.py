import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

t = sp.Symbol('t')
z = sp.Function('z')

ode = z(t).diff(t,3) + 3*z(t).diff(t,2) + 3*z(t).diff(t) + z(t) - sp.exp(-t)
sol = sp.dsolve(ode, z(t))
print('Solucion general:', sol)

t_vals = np.linspace(0, 8, 400)
configs = [(1,0,0),(0,1,0),(0,0,1),(1,1,1)]
labels  = ['C1=1,C2=0,C3=0','C1=0,C2=1,C3=0',
           'C1=0,C2=0,C3=1','C1=C2=C3=1']

plt.figure(figsize=(9,5))
for (C1,C2,C3), label in zip(configs, labels):
    z_vals = np.exp(-t_vals)*(C1 + C2*t_vals + C3*t_vals**2
                               + (1/6)*t_vals**3)
    plt.plot(t_vals, z_vals, linewidth=1.8, label=label)

plt.axhline(0, color='black', linewidth=0.6, linestyle='--')
plt.title("Familia de soluciones — z''' + 3z'' + 3z' + z = e^(-t)")
plt.xlabel('t'); plt.ylabel('z(t) (altitud)')
plt.legend(fontsize=9); plt.grid(True, alpha=0.3)
plt.tight_layout(); plt.show()