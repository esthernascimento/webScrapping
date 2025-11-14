from selenium import webdriver
from selenium.webdriver.common.by import By

import os
import time

driver = webdriver.Chrome()

driver.get("https://www.wepink.com.br")
time.sleep(5)

produtos = driver.find_elements(By.XPATH, "//a[contains(@class, 'vtex-product-summary-2-x-clearLink')]")

for perfumes in produtos:
    titulo = perfumes.find_element(By.XPATH, ".//h3").text
    preco = perfumes.find_element(By.XPATH, ".//p").text

    with open("documento.csv", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{titulo}; {preco}{os.linesep}")

input(" ")

