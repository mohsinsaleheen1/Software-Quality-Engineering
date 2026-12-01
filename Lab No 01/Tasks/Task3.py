from selenium import webdriver
driver = webdriver.Chrome()
driver.get("https://www.saylaniit.com")
before_refresh = driver.title
driver.refresh()
after_refresh = driver.title
if before_refresh == after_refresh :
    print("The title remained the same before and after refresh.")
else:
    print("The title changed.")
driver.quit()