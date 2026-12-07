import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("http://127.0.0.1:5500/registro.html")

    wait = WebDriverWait(driver, 10)

    # 1. Llenar campos del formulario
    wait.until(EC.presence_of_element_located((By.ID, "nombre"))).send_keys("Daniel")
    driver.find_element(By.ID, "apellido").send_keys("Fuentes")
    driver.find_element(By.ID, "usuario").send_keys("12345")
    driver.find_element(By.ID, "email").send_keys("daniel.prueba@correo.com")
    driver.find_element(By.ID, "password").send_keys("PassSeguro123!")

    # 2. Hacer clic en "Crear cuenta"
    btn_enviar = driver.find_element(By.CSS_SELECTOR, "button.submit-btn")
    btn_enviar.click()

    # 3. Verificar que se actualizó la sección "Información ingresada por el usuario"
    nombre_texto = wait.until(
        EC.text_to_be_present_in_element((By.ID, "nombre-info"), "Nombre: Daniel")
    )
    assert nombre_texto, "No se reflejó el nombre enviado"

    usuario_texto = driver.find_element(By.ID, "usuario-info").text
    assert usuario_texto == "Usuario: 12345", f"Valor inesperado: {usuario_texto}"

    # 4. Verificar que aparece en "Usuarios registrados"
    lista_usuarios = driver.find_element(By.ID, "usuarios-registrados").text
    assert "Daniel Fuentes" in lista_usuarios

    print("Prueba de registro exitosa.")
    time.sleep(2)

finally:
    driver.quit()