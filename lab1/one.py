# from selenium import webdriver
# driver = webdriver.Chrome()
# import time
# # Site 1
# driver.get("https://www.google.com/")
# print("Title", driver.title)
# time.sleep(2)
# # Site 2
# driver.get("https://www.w3schools.com")
# print("Title", driver.title)
# time.sleep(2)
# # Site 3
# driver.get("https://www.tpointtech.com")
# print("Title", driver.title)
# time.sleep(2)
# # Back 1
# driver.back()
# print("After Back Title", driver.title)
# time.sleep(2)
# # Back 2
# driver.back()
# print("After Back Title", driver.title)
# time.sleep(2)
# # Forward 1
# driver.forward()
# print("After Forward Title", driver.title)
# time.sleep(2)
# # Forward
# driver.forward()
# print("After Forward Title", driver.title)
# time.sleep(2)
# # Quit
# driver.quit()


# from selenium import webdriver
# driver = webdriver.Chrome()
# import time
# # Site 1
# driver.get("https://smiu.edu.pk")
# print("Title", driver.title)
# print("Current Url", driver.current_url)
# time.sleep(2)
# # Site 2
# driver.get("https://www.saylanimit.com")
# print("Title", driver.title)
# print("Current Url", driver.current_url)
# time.sleep(2)
# # Site 3
# driver.get("https://gpilandhi.com")
# print("Title", driver.title)
# print("Current Url", driver.current_url)
# time.sleep(2)
# # Back 1
# driver.back()
# print("After Back Title", driver.title)
# time.sleep(2)
# # Back 2
# driver.back()
# print("After Back Title", driver.title)
# time.sleep(2)
# # Forward 1
# driver.forward()
# print("After Forward Title", driver.title)
# time.sleep(2)
# # Forward
# driver.forward()
# print("After Forware Title", driver.title)
# time.sleep(2)
# # Quit
# driver.quit()

# from selenium import webdriver
# driver = webdriver.Chrome()
# driver.get("https://gpilandhi.com")
# before_refresh = driver.title
# driver.refresh()
# after_refresh = driver.title
# if before_refresh == after_refresh :
#     print("The title remained the same before and after refresh.")
# driver.quit()

from selenium import webdriver
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://smiu.edu.pk")
print("First Site Title :", driver.title)
print("First Site URL :", driver.current_url)
driver.get("https://gpilandhi.com")
print("Second Site Title :", driver.title)
print("Second Site URL :", driver.current_url)
driver.back()
print("After Back Current Title :", driver.title)
driver.forward()
print("After Forward Current Title :", driver.title)
driver.refresh()
print("After Refresh Current Title :", driver.title)
driver.quit()