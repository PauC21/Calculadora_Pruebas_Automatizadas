import asyncio
import os
from playwright.async_api import async_playwright

# Crear carpeta de capturas si no existe
SCREENSHOT_DIR = "screenshots"
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

async def probar_operacion(page, valor1, valor2, operacion, esperado, nombre_prueba):
    # Ingresar valores
    await page.fill("#number1Field", str(valor1))
    await page.fill("#number2Field", str(valor2))

    # Seleccionar operación
    await page.select_option("#selectOperationDropdown", label=operacion)

    # Clic en calcular
    await page.click("#calculateButton")

    # Pequeña pausa
    await page.wait_for_timeout(300)

    # Verificar si hay error
    error = (await page.text_content("#errorMsgField")).strip()
    if error != "":
        resultado = error
    else:
        resultado = await page.input_value("#numberAnswerField")

    # Guardar screenshot
    screenshot_path = os.path.join(SCREENSHOT_DIR, f"{nombre_prueba}.png")
    await page.screenshot(path=screenshot_path)
    print(f"📸 Captura guardada en: {screenshot_path}")

    # Validar
    if resultado == str(esperado):
        print(f"✅ {valor1} {operacion} {valor2} = {resultado} (Correcto)")
    else:
        print(f"❌ {valor1} {operacion} {valor2} = {resultado}, esperado {esperado}")

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False, slow_mo=200)
        page = await browser.new_page()
        await page.goto("https://testsheepnz.github.io/BasicCalculator.html")

        # --- Ejemplos con capturas ---
        await probar_operacion(page, 10, 2, "Divide", 5, "division_positivos")
        await probar_operacion(page, 10, 0, "Divide", "Divide by zero error!", "division_por_cero")
        
        print("🔹 Todas las pruebas terminaron")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
