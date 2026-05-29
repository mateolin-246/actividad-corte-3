import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

t = sp.Symbol('t')
T = sp.Function('T')

ode = T(t).diff(t,3) - 3*T(t).diff(t,2) + 4*T(t) - 12
sol = sp.dsolve(ode, T(t))
print('Solucion general:', sol)

r = sp.Symbol('r')
raices = sp.solve(r**3 - 3*r**2 + 4, r)
print('Raices:', raices)

t_vals = np.linspace(0, 3, 400)
configs = [(1,0,0),(0,0.1,0),(0,0,0.1),(0.5,0.1,0.1)]
labels  = ['C1=1,C2=0,C3=0','C1=0,C2=0.1,C3=0',
           'C1=0,C2=0,C3=0.1','C1=0.5,C2=0.1,C3=0.1']

plt.figure(figsize=(9,5))
for (C1,C2,C3), label in zip(configs, labels):
    T_vals = C1*np.exp(-t_vals) + C2*np.exp(2*t_vals) + C3*t_vals*np.exp(2*t_vals) + 3
    plt.plot(t_vals, T_vals, linewidth=1.8, label=label)

plt.axhline(3, color='gray', linewidth=0.8, linestyle='--', label='Tp = 3')
plt.title("Familia de soluciones — T''' - 3T'' + 4T = 12")
plt.xlabel('t'); plt.ylabel('T(t)')
plt.legend(fontsize=9); plt.grid(True, alpha=0.3)
plt.tight_layout(); plt.show()