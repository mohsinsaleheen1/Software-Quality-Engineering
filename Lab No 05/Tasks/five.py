# from selenium import webdriver 
# from pathlib import Path
# from selenium.webdriver.common.by import By 
# from selenium.webdriver.support.ui import WebDriverWait 
# from selenium.webdriver.support import expected_conditions as EC 
# url = Path("dynamic_test.html").resolve().as_uri()
# driver = webdriver.Chrome() 
# try: 
#  driver.get(url) 
#  wait = WebDriverWait(driver, 10) 
#  # Wait until the button is visible and enabled. 
#  btn = wait.until( 
#  EC.element_to_be_clickable((By.ID, "enableAfter")) 
#  ) 
#  btn.click() 
#  print("Button clicked after it became clickable.") 
#  # Wait until the color-change element is visible. 
#  box = wait.until( 
#  EC.visibility_of_element_located((By.ID, "delayedBox")) 
#  ) 
#  print("Color change element visible:", box.text) 
# finally: 
#  driver.quit()


import time
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
URL = Path("dynamic_test.html").resolve().as_uri()
def test_implicit_wait():
    driver = webdriver.Chrome()
    try:
        driver.implicitly_wait(10)
        start = time.perf_counter()
        driver.get(URL)
        btn = driver.find_element(By.ID, "enableAfter")
        elapsed = time.perf_counter() - start
        print(f"[Implicit Wait] Located element in {elapsed:.2f}s | enabled={btn.is_enabled()} | text='{btn.text}'")
    finally:
        driver.quit()
def test_explicit_wait():
    driver = webdriver.Chrome()
    try:
        start = time.perf_counter()
        driver.get(URL)
        wait = WebDriverWait(driver, 10)
        btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
        elapsed = time.perf_counter() - start
        print(f"[Explicit Wait] Located clickable element in {elapsed:.2f}s | enabled={btn.is_enabled()} | text='{btn.text}'")
    finally:
        driver.quit()
if __name__ == "__main__":
    test_implicit_wait()
    test_explicit_wait()