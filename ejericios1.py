import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

t = sp.Symbol('t')
v = sp.Function('v')

ode = v(t).diff(t,3) + 2*v(t).diff(t,2) + 2*v(t).diff(t) + v(t)
sol = sp.dsolve(ode, v(t))
print("Solución general:", sol)

r = sp.Symbol('r')
raices = sp.solve(r**3 + 2*r**2 + 2*r + 1, r)
print("Raíces:", raices)

t_vals = np.linspace(0, 8, 400)
configs = [(1,0,0),(0,1,0),(0,0,1),(1,1,1),(2,-1,1)]
labels  = ['C₁=1,C₂=0,C₃=0','C₁=0,C₂=1,C₃=0','C₁=0,C₂=0,C₃=1',
           'C₁=1,C₂=1,C₃=1','C₁=2,C₂=-1,C₃=1']

plt.figure(figsize=(9,5))
for (C1,C2,C3), label in zip(configs, labels):
    v_vals = (C1*np.exp(-t_vals)
              + np.exp(-t_vals/2)*(C2*np.cos(np.sqrt(3)/2*t_vals)
                                  + C3*np.sin(np.sqrt(3)/2*t_vals)))
    plt.plot(t_vals, v_vals, linewidth=1.8, label=label)

plt.axhline(0, color='black', linewidth=0.6, linestyle='--')
plt.title("Familia de soluciones — v''' + 2v'' + 2v' + v = 0")
plt.xlabel("t"); plt.ylabel("v(t)")
plt.legend(fontsize=9); plt.grid(True, alpha=0.3)
plt.tight_layout(); plt.show()