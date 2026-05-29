import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

t = sp.Symbol('t')
x = sp.Function('x')

ode = x(t).diff(t,4) + 8*x(t).diff(t,2) + 16*x(t)
sol = sp.dsolve(ode, x(t))
print('Solucion general:', sol)

r = sp.Symbol('r')
raices = sp.solve(r**4 + 8*r**2 + 16, r)
print('Raices:', raices)

t_vals = np.linspace(0, 6, 500)
configs = [(1,0,0,0),(0,1,0,0),(0,0,1,0),(1,0.5,1,0.5)]
labels  = ['C1=1,C2=0,C3=0,C4=0','C1=0,C2=1,C3=0,C4=0',
           'C1=0,C2=0,C3=1,C4=0','C1=1,C2=0.5,C3=1,C4=0.5']

plt.figure(figsize=(9,5))
for (C1,C2,C3,C4), label in zip(configs, labels):
    x_vals = ((C1 + C2*t_vals)*np.cos(2*t_vals)
              + (C3 + C4*t_vals)*np.sin(2*t_vals))
    plt.plot(t_vals, x_vals, linewidth=1.8, label=label)

plt.axhline(0, color='black', linewidth=0.6, linestyle='--')
plt.title("Familia de soluciones — x⁽⁴⁾ + 8x'' + 16x = 0")
plt.xlabel('t'); plt.ylabel('x(t)')
plt.legend(fontsize=9); plt.grid(True, alpha=0.3)
plt.tight_layout(); plt.show()
