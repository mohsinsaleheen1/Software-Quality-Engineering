"""Lab 04 - Handling Alerts & Pop-ups (DemoQA /alerts): simple alert, confirm, prompt."""
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from common import make_driver
URL = os.environ.get("ALERTS_URL", "https://demoqa.com/alerts")
MY_NAME = "Mohsin Saleheen"
os.makedirs("screenshots", exist_ok=True)
driver = make_driver()
wait = WebDriverWait(driver, 10)
try:
    # ---------- Task 1a: simple alert ----------
    driver.get(URL)
    driver.find_element(By.ID, "alertButton").click()
    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("Alert text:", alert.text)
    alert.accept()                                   # OK
    print("Alert accepted.")
    # ---------- Task 1b + 2: confirm dialog, dismiss, read page result ----------
    driver.find_element(By.ID, "confirmButton").click()
    wait.until(EC.alert_is_present())
    confirm = driver.switch_to.alert
    print("Confirm text:", confirm.text)
    confirm.dismiss()                                # Cancel
    confirm_result = driver.find_element(By.ID, "confirmResult").text
    print("Page result:", confirm_result)
    assert "Cancel" in confirm_result, "page should report that Cancel was selected"
    driver.save_screenshot("screenshots/confirm_result.png")
    # ---------- Task 1c + 3: prompt dialog, enter name, verify response ----------
    driver.find_element(By.ID, "promtButton").click()   # (sic) DemoQA's ID is misspelled
    wait.until(EC.alert_is_present())
    prompt = driver.switch_to.alert
    print("Prompt message:", prompt.text)
    prompt.send_keys(MY_NAME)
    prompt.accept()
    prompt_result = driver.find_element(By.ID, "promptResult").text
    print("Prompt response:", prompt_result)
    assert MY_NAME in prompt_result, "entered name should appear in the response"
    driver.save_screenshot("screenshots/prompt_result.png")
    print("RESULT: PASS - all three dialog types handled and verified")
finally:
    driver.quit()
