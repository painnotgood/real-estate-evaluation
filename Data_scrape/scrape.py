from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import time

option = webdriver.ChromeOptions()
option.add_experimental_option("detach", True)

PATH = "C:\\Program Files (x86)\\chromedriver.exe"
service = Service(executable_path=PATH)
driver = webdriver.Chrome(options=option, service=service)

file = open("gianha.txt", "a", encoding="utf-8")
file1 = open("area.txt", "a", encoding="utf-8")
file2 = open("diachi.txt", "a", encoding="utf-8")
try:
    num = 1
    a = "https://mogi.vn/ho-chi-minh/quan-10/mua-nha?cp=" + str(num)

    while(num <= 2):
        driver.get("https://mogi.vn/ho-chi-minh/quan-10/mua-nha?cp=" + str(num))
        time.sleep(5)

        elements = driver.find_elements(By.CLASS_NAME, "price")
        for element in elements:
            file.write(element.text+"\n")

        elements1 = driver.find_elements(By.CLASS_NAME, "prop-attr")
        for element1 in elements1:
            file1.write(element1.text+"\n")

        elements2 = driver.find_elements(By.CLASS_NAME, "prop-title")
        for element2 in elements2:
            file2.write(element2.text + "\n")

        num = num+1

finally:
    driver.quit()