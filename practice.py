from selenium import webdriver 
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
driver = webdriver.Chrome()
driver.get("https://www.google.com")
search = driver.find_element(By.NAME, "q")
search.send_keys("Selenium webDriver Tutorial")
time.sleep(5)
search.clear()
search.send_keys("Software Quality Engineering")
time.sleep(7)
print("Result Page title:", driver.title)