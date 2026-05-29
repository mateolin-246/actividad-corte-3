import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

t = sp.Symbol('t')
theta = sp.Function('theta')

ode = theta(t).diff(t,3) + 6*theta(t).diff(t,2) + 9*theta(t).diff(t)

sol = sp.dsolve(ode, theta(t), ics={
    theta(0): 0,
    theta(t).diff(t).subs(t,0): 0,
    theta(t).diff(t,2).subs(t,0): 4
})
print("Solución:", sol)

t_vals = np.linspace(0, 4, 400)
theta_vals = 4/9 - (4/9)*np.exp(-3*t_vals) - (4/3)*t_vals*np.exp(-3*t_vals)

plt.figure(figsize=(9,5))
plt.plot(t_vals, theta_vals, color='steelblue', linewidth=2, label=r'$\theta(t) = \frac{4}{9} - \frac{4}{9}e^{-3t} - \frac{4}{3}te^{-3t}$')
plt.axhline(4/9, color='gray', linewidth=0.8, linestyle='--', label='Posición final = 4/9')
plt.title("Posición angular del brazo robótico θ(t)")
plt.xlabel("t (tiempo)"); plt.ylabel("θ(t) (radianes)")
plt.legend(); plt.grid(True, alpha=0.3)
plt.tight_layout(); plt.show()