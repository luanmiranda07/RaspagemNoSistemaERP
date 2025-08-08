from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from time import sleep

driver = webdriver.Chrome()
driver.get("https://iontech.nomus.com.br/iontech/Login.do?metodo=PreLogin")
sleep(3)

driver.find_element(By.XPATH,'//*[@id="campologin"]').send_keys("Implantacao1")
sleep(1)
driver.find_element(By.XPATH,'//*[@id="login_form"]/div/main/div/section[3]/div[2]/input').send_keys("dddluan123")

driver.find_element(By.XPATH,'//*[@id="login_form"]/div/main/div/section[4]/input').click()
sleep(3)

pes = driver.find_element(By.XPATH,'//*[@id="itensmenu"]')
pes.send_keys("Produtos")
sleep(2)
pes.send_keys(Keys.ENTER)

driver.find_element(By.NAME,'nomePesquisa').send_keys("BSP.09")
sleep(2)
q = driver.find_element(By.NAME,'qtdeRegistrosPorPagina')
q.clear()
q.send_keys("1000")
sleep(2)
driver.find_element(By.XPATH,'//*[@id="botao_pesquisar"]').click()
sleep(3)

codigos_secundarios = driver.find_elements(By.CSS_SELECTOR,'li')

cont = 1
for codigo in codigos_secundarios:
    texo = codigo.text
    if texo.endswith("E"):
        print(f"{cont}-{texo}")
        cont+=1

driver.quit()