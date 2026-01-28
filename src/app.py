from time import sleep
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

servico = Service(ChromeDriverManager().install())
navegador = webdriver.Chrome(service=servico)

#Login
navegador.get(r'C:\Users\Desktop\Documents\Python e Selenium/docs/login.html')
navegador.find_element('xpath', '//*[@id="formulario"]/div/input[1]').send_keys('gabrielrodrigues@gmail.com')
navegador.find_element('xpath', '//*[@id="formulario"]/div/input[2]').send_keys('0995')
navegador.find_element('xpath', '//*[@id="formulario"]/div/a/button').click()
#Cadastro
navegador.find_element('xpath', '//*[@id="formulario"]/div/input[1]').send_keys('Gabriel Alves')
navegador.find_element('xpath', '//*[@id="formulario"]/div/input[2]').send_keys('Diadema')
navegador.find_element('xpath', '//*[@id="formulario"]/div/input[3]').send_keys('São Paulo')
navegador.find_element('xpath', '//*[@id="formulario"]/div/input[4]').send_keys('Brasil')
sleep(2)
navegador.find_element('xpath', '//*[@id="download"]').click()
sleep(2)
