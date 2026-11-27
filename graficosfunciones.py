# Esto va PRIMERO, muy importante
import matplotlib
matplotlib.use('qt5agg')
import matplotlib.pyplot as plt

import sympy
from sympy.plotting import plot3d

sympy.init_printing()

x = sympy.Symbol("x", real=True)
y = sympy.Symbol("y", real=True)

f = 2 * x + 3 * y

grafica = plot3d(f, (x, -5, 5), (y, -5, 5), title="f(x,y) = 2x + 3y")

# Abre la ventana interactiva
plt.show(block=True)