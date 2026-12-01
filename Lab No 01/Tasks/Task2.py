from selenium import webdriver
driver = webdriver.Chrome()
import time
# Site 1
driver.get("https://smiu.edu.pk")
print("Title", driver.title)
print("Current Url", driver.current_url)
time.sleep(2)
# Site 2
driver.get("https://www.saylanimit.com")
print("Title", driver.title)
print("Current Url", driver.current_url)
time.sleep(2)
# Site 3
driver.get("https://www.w3schools.com/")
print("Title", driver.title)
print("Current Url", driver.current_url)
time.sleep(2)
# Back 1
driver.back()
print("After Back Title", driver.title)
time.sleep(2)
# Back 2
driver.back()
print("After Back Title", driver.title)
time.sleep(2)
# Forward 1
driver.forward()
print("After Forward Title", driver.title)
time.sleep(2)
# Forward
driver.forward()
print("After Forware Title", driver.title)
time.sleep(2)
# Quit
driver.quit()