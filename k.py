from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Abre o navegador
driver = webdriver.Chrome()

try:
    # Acessa o site de login
    driver.get("https://the-internet.herokuapp.com/login")

    # Localiza os campos corretos (username e password)
    username = driver.find_element(By.ID, "username")
    password = driver.find_element(By.ID, "password")

    # Digita as credenciais válidas do site de teste
    username.send_keys("tomsmith")
    password.send_keys("SuperSecretPassword!")

    # Pressiona Enter para logar
    password.send_keys(Keys.RETURN)

    # Espera um pouco para a página carregar
    time.sleep(2)

    # Verifica se o login foi bem-sucedido
    success_message = driver.find_element(By.CSS_SELECTOR, ".flash.success").text

    if "You logged into a secure area!" in success_message:
        print("✅ Teste passou: Login realizado com sucesso.")
    else:
        print("❌ Teste falhou: Login não funcionou.")

finally:
    # Mantém o navegador aberto até você apertar ENTER
    input("Pressione ENTER para fechar o navegador...")
    driver.quit()
