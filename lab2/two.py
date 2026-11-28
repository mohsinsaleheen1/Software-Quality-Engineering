# from selenium import webdriver
# from selenium.webdriver.common.by import By
# driver = webdriver.Chrome()
# driver.get("https://www.wikipedia.org/")
# links = driver.find_elements(By.TAG_NAME,'a')
# print('total number of links',len(links))
# driver.quit()

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# driver = webdriver.Chrome()
# # Open login page
# driver.get("https://www.saucedemo.com/")
# # 1. Locate username using Id
# username_id = driver.find_element(By.ID,"user-name")
# print("Username found using ID")
# # 2. Locate username using CSS Selector
# username_css = driver.find_element(By.CSS_SELECTOR, "#user-name")
# print("Username found by CSS Selector")
# # 3. Locate username using XPath
# username_xpath = driver.find_element(By.XPATH, '//input[@id="user-name"]')
# print("Username found by using XPath")
# driver.quit()

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# driver = webdriver.Chrome()
# driver.get('https://www.w3schools.com/html/html_forms.asp')
# inputs = driver.find_elements(By.CSS_SELECTOR,'input[type="text"]')
# print("Total text inputs:", len(inputs))
# for field in inputs:
#     print("Input ID:",field.get_attribute("id"))
# driver.quit()

# from selenium import webdriver 
# from selenium.webdriver.common.by import By 
# driver = webdriver.Chrome() 
# driver.get("https://www.w3schools.com/html/html_tables.asp")
# cell = driver.find_element( By.XPATH, "//table//tr[3]/td[2]" )
# print("Cell text:", cell.text)
# driver.quit()

from selenium import webdriver
from selenium.webdriver.common.by import By
import time
# Step 1: Open a web page containing an HTML table
driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/tables")
time.sleep(2)
# Step 2 & 3: Write an XPath expression to locate the 2nd <td> inside the 3rd <tr>, and use find_element()
xpath_expr = "//table[@id='table1']/tbody/tr[3]/td[2]"
cell = driver.find_element(By.XPATH, xpath_expr)
# Step 4: Print the located cell's text
print("Target XPath Expression:", xpath_expr)
print("Located Table Cell Content:", cell.text)
# Step 5: Close the browser
driver.quit()