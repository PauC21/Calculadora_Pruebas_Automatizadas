from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import Select
import time
import os

# 📂 Crear carpeta para screenshots si no existe
SCREENSHOT_DIR = "screenshots_selenium"
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

# Inicializar navegador
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://testsheepnz.github.io/BasicCalculator.html")
time.sleep(2)

# --- Función para probar operaciones ---
def probar_operacion(valor1, valor2, operacion, esperado, nombre_prueba=None):
    # Ingresar valores
    driver.find_element(By.ID, "number1Field").clear()
    driver.find_element(By.ID, "number1Field").send_keys(valor1)

    driver.find_element(By.ID, "number2Field").clear()
    driver.find_element(By.ID, "number2Field").send_keys(valor2)

    # Seleccionar operación
    select = Select(driver.find_element(By.ID, "selectOperationDropdown"))
    select.select_by_visible_text(operacion)

    # Clic en calcular
    driver.find_element(By.ID, "calculateButton").click()
    time.sleep(1)

    # Verificar si hay mensaje de error
    error = driver.find_element(By.ID, "errorMsgField").text.strip()
    
    if error:  # si hay error, usarlo como resultado
        resultado = error
    else:  # si no hay error, tomar el valor calculado
        resultado = driver.find_element(By.ID, "numberAnswerField").get_attribute("value")

    # 📸 Guardar screenshot con nombre dinámico
    if not nombre_prueba:
        nombre_prueba = f"{operacion}_{valor1}_{valor2}"
    screenshot_path = os.path.join(SCREENSHOT_DIR, f"{nombre_prueba}.png")
    driver.save_screenshot(screenshot_path)
    print(f"📸 Captura guardada en: {screenshot_path}")

    # Validación
    if resultado == str(esperado):
        print(f"✅ {valor1} {operacion} {valor2} = {resultado} (Correcto)")
    else:
        print(f"❌ {valor1} {operacion} {valor2} = {resultado}, esperado {esperado}")

# --- Pruebas ---
#probar_operacion(10, 0, "Divide", "Divide by zero error!")

# Cerrar navegador
driver.quit()
