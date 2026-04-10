from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

# Configuración del driver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

# Abrir la página
driver.get("https://www.corotos.com.do/anuncio/vehiculos/jeepetas-camionetas/venta-de-oportunidad-jeep-laredo-4x4-2012-aq09y63")

# Esperar que cargue bien
time.sleep(15)

# Nombre del producto
try:
    nombre = driver.find_element(By.CSS_SELECTOR, "h1").text
except:
    nombre = "No se encontró el nombre del producto"

# Captura todo el bloque del precio
try:
    bloque_precio = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//span[contains(text(),'RD$')]/.."))
    )
    precio = bloque_precio.text  # Esto captura "RD$ 580,000"
except:
    precio = "No se encontró el precio"

print("Nombre del producto:", nombre)
print("Precio:", precio)

driver.quit()

with open("resultado.txt", "w", encoding="utf-8") as archivo:
    archivo.write(f"Nombre del producto: {nombre}\n")
    archivo.write(f"Precio: {precio}\n")

