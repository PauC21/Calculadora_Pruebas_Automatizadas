const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');

// 📂 Carpeta para guardar pantallazos
const SCREENSHOT_DIR = path.join(__dirname, "screenshots_puppeteer");
if (!fs.existsSync(SCREENSHOT_DIR)) {
  fs.mkdirSync(SCREENSHOT_DIR);
}

async function probar_operacion(page, valor1, valor2, operacion, esperado) {
  // Limpiar campos
  await page.$eval('#number1Field', el => el.value = '');
  await page.$eval('#number2Field', el => el.value = '');

  // Ingresar valores
  await page.type('#number1Field', String(valor1));
  await page.type('#number2Field', String(valor2));

  // 🔧 Mapa de operaciones: texto → valor real del <option>
  const mapaOperaciones = {
    "Add": "0",
    "Subtract": "1",
    "Multiply": "2",
    "Divide": "3",
    "Concatenate": "4"
  };

  const valorOperacion = mapaOperaciones[operacion];
  if (!valorOperacion) {
    console.error(`❌ Operación no válida: ${operacion}`);
    return;
  }

  // Seleccionar operación
  await page.select('#selectOperationDropdown', valorOperacion);

  // Click en calcular
  await page.click('#calculateButton');

  // Espera breve para que aparezca el resultado o el error
  await new Promise(r => setTimeout(r, 300));

  // Obtener mensaje de error y resultado
  const error = await page.evaluate(() => (document.querySelector('#errorMsgField')?.textContent || '').trim());
  const resultado = await page.evaluate(() => (document.querySelector('#numberAnswerField')?.value || '').trim());

  // Determinar qué comparar
  const valorFinal = error !== '' ? error : resultado;

  // 📸 Guardar pantallazo
  const nombreArchivo = `${operacion}_${valor1}_${valor2}.png`.replace(/\s+/g, "_");
  const ruta = path.join(SCREENSHOT_DIR, nombreArchivo);
  await page.screenshot({ path: ruta });
  console.log(`📸 Captura guardada en: ${ruta}`);

  // Verificar
  if (valorFinal === String(esperado)) {
    console.log(`✅ ${valor1} ${operacion} ${valor2} = ${valorFinal} (Correcto)`);
  } else {
    console.log(`❌ ${valor1} ${operacion} ${valor2} = ${valorFinal}, esperado ${esperado}`);
  }
}

async function runTests() {
  const browser = await puppeteer.launch({ headless: false, slowMo: 200 });
  const page = await browser.newPage();
  await page.goto("https://testsheepnz.github.io/BasicCalculator.html");

  // --- Ejemplo de pruebas ---
  await probar_operacion(page, 5, 3, "Concatenate", "53");
  await probar_operacion(page, -9, -4, "Concatenate", "-9-4");
  await probar_operacion(page, "a", 5, "Concatenate", "a5");
  await probar_operacion(page, "c", "a", "Concatenate", "ca");



  console.log("🔹 Todas las pruebas terminaron");
  await browser.close();
}

runTests();
