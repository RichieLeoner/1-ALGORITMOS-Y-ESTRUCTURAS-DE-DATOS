import numpy as np
import matplotlib.pyplot as plt

# Generar valores para x (de -2π a 2π)
x = np.linspace(-2*np.pi, 2*np.pi, 100)

# Calcular seno y coseno
y_sin = np.sin(x)
y_cos = np.cos(x)

# Crear el gráfico
plt.figure(figsize=(8, 6))
plt.plot(x, y_sin, label='Seno', color='blue')
plt.plot(x, y_cos, label='Coseno', color='red')
plt.title('Funciones Seno y Coseno')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.legend()
plt.show()