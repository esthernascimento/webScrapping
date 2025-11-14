from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import os

driver = webdriver.Chrome()
driver.get("https://www.kabum.com.br/hardware/processadores")

WebDriverWait(driver, 20).until(
    EC.presence_of_all_elements_located((By.XPATH, "//div[contains(@class, 'sc-27518a44-5 iaZYUh')]"))
)

itens = driver.find_elements(By.XPATH, "//div[contains(@class, 'sc-27518a44-5 iaZYUh')]")

print("Itens encontrados:", len(itens))

with open("kabum.csv", "a", encoding="utf-8") as arq:
    for item in itens:
        print("ITEM\n", item.text)
        arq.write(item.text + os.linesep)

input(" ")
