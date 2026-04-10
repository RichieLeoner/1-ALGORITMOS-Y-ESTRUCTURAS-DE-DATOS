"""
============================================================
 hecho por: Richie Rosario # 2014-1648
============================================================

Este archivo contiene 5 ejemplos prácticos en Python:

1. Dibujo con Turtle
2. Detección de rostros con OpenCV
3. Gráfica de Seno y Coseno con Matplotlib
4. Conversión de imagen a escala de grises
5. Web Scraping con Selenium (extrae datos de Corotos)

REQUISITOS:
Antes de ejecutar, asegúrate de tener las siguientes librerías instaladas:

    pip install opencv-python numpy matplotlib selenium webdriver-manager

NOTAS:
- Asegúrate de tener el archivo 'cara.jpg' en la misma carpeta del script para los ejemplos 2 y 4.
- Ejecuta este script en un entorno compatible con interfaces gráficas (no en terminales sin GUI).
- El ejemplo 5 abrirá el navegador automáticamente. Espera unos segundos para que cargue la página.

Puedes ejecutar este archivo completo o copiar y pegar por secciones según el ejemplo que quieras probar.

============================================================
"""


# ===================== 1. Dibujar formas con Turtle =====================
import turtle

t = turtle.Turtle()
t.speed(2)

# Cuadrado
t.penup()
t.goto(-150, 0)
t.pendown()
t.color("blue")
for _ in range(4):
    t.forward(100)
    t.right(90)

# Rectángulo
t.penup()
t.goto(50, 0)
t.pendown()
t.color("red")
for _ in range(2):
    t.forward(150)
    t.right(90)
    t.forward(80)
    t.right(90)

turtle.done()


# ===================== 2. Detección de rostro con OpenCV =====================
import cv2

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
img = cv2.imread('cara.jpg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

for (x, y, w, h) in faces:
    cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)

img = cv2.resize(img, (0, 0), fx=0.5, fy=0.5)

cv2.imshow('Rostros Detectados', img)
cv2.waitKey(0)
cv2.destroyAllWindows()


# ===================== 3. Gráfica de Seno y Coseno =====================
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-2 * np.pi, 2 * np.pi, 100)
y_sin = np.sin(x)
y_cos = np.cos(x)

plt.figure(figsize=(8, 6))
plt.plot(x, y_sin, label='Seno', color='blue')
plt.plot(x, y_cos, label='Coseno', color='red')
plt.title('Funciones Seno y Coseno')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
plt.legend()
plt.show()


# ===================== 4. Redimensionar y convertir a escala de grises con OpenCV =====================
img = cv2.imread('cara.jpg')
img_pequena = cv2.resize(img, (0, 0), fx=0.5, fy=0.5)
gray_img = cv2.cvtColor(img_pequena, cv2.COLOR_BGR2GRAY)

cv2.imshow('Imagen en Blanco y Negro (Pequeña)', gray_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite('imagen_gris_pequena.jpg', gray_img)


# ===================== 5. Scraping con Selenium =====================
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://www.corotos.com.do/anuncio/vehiculos/jeepetas-camionetas/venta-de-oportunidad-jeep-laredo-4x4-2012-aq09y63")
time.sleep(5)

try:
    nombre = driver.find_element(By.CSS_SELECTOR, "h1").text
except:
    nombre = "No se encontró el nombre del producto"

try:
    bloque_precio = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//span[contains(text(),'RD$')]/.."))
    )
    precio = bloque_precio.text
except:
    precio = "No se encontró el precio"

print("Nombre del producto:", nombre)
print("Precio:", precio)

driver.quit()

with open("resultado.txt", "w", encoding="utf-8") as archivo:
    archivo.write(f"Nombre del producto: {nombre}\n")
    archivo.write(f"Precio: {precio}\n")
