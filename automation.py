from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver=webdriver.Chrome()
driver.get(r"C:\Users\User\OneDrive\Desktop\selenium1\index.html")
time.sleep(2)

username=driver.find_element(By.ID,"username")
password=driver.find_element(By.ID,"password")
button=driver.find_element(By.TAG_NAME,"button")
username.send_keys("admin")
password.send_keys("123")
button.click()
time.sleep(2)

driver.quit()
print("Script Started")
