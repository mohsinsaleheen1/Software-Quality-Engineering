import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)

first_name = driver.find_element(By.ID, "firstName")
last_name = driver.find_element(By.ID, "lastName")
email = driver.find_element(By.ID, "userEmail")
mobile = driver.find_element(By.ID, "userNumber")

first_name.send_keys("Mohsin")
last_name.send_keys("Saleheen")
email.send_keys("mohsin@example.com")
mobile.send_keys("03012345465")

gender_label = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']")
driver.execute_script("arguments[0].scrollIntoView(true);", gender_label)
time.sleep(0.5)
gender_label.click()

gender_input = driver.find_element(By.ID, "gender-radio-1")

print("First Name:", first_name.get_attribute("value"))
print("Last Name:", last_name.get_attribute("value"))
print("Email:", email.get_attribute("value"))
print("Mobile:", mobile.get_attribute("value"))
print("Gender Selected (Male):", gender_input.is_selected())

time.sleep(2)
driver.quit()