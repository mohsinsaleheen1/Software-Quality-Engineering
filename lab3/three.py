
# Hassan-Raza0 Github ID LAB Teacher

# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By

# driver = webdriver.Chrome()
# driver.maximize_window()
# driver.get("https://demoqa.com/automation-practice-form")
# time.sleep(2)

# first_name = driver.find_element(By.ID, "firstName")
# last_name = driver.find_element(By.ID, "lastName")
# email = driver.find_element(By.ID, "userEmail")
# mobile = driver.find_element(By.ID, "userNumber")

# first_name.send_keys("Mohsin")
# last_name.send_keys("Saleheen")
# email.send_keys("mohsin@example.com")
# mobile.send_keys("03012345465")

# gender_label = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']")
# driver.execute_script("arguments[0].scrollIntoView(true);", gender_label)
# time.sleep(0.5)
# gender_label.click()

# gender_input = driver.find_element(By.ID, "gender-radio-1")

# print("First Name:", first_name.get_attribute("value"))
# print("Last Name:", last_name.get_attribute("value"))
# print("Email:", email.get_attribute("value"))
# print("Mobile:", mobile.get_attribute("value"))
# print("Gender Selected (Male):", gender_input.is_selected())

# time.sleep(2)
# driver.quit()


# """Exercise 4 - Checkbox State Verification (DemoQA 'Hobbies' checkboxes)."""
# import os
# from selenium.webdriver.common.by import By
# from common import make_driver
# URL = os.environ.get("FORM_URL", "https://demoqa.com/automation-practice-form")
# driver = make_driver()
# try:
#     driver.get(URL)

#     checkbox = driver.find_element(By.ID, "hobbies-checkbox-1")          # "Sports"
#     label = driver.find_element(By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']")

#     # Record the initial state - never assume it
#     initial = checkbox.is_selected()
#     print("Initial state          :", initial)

#     # Click once (the input is hidden, so click the label) and verify it flipped
#     label.click()
#     after_first = checkbox.is_selected()
#     print("After first click      :", after_first)
#     print("  ->", "PASS" if after_first != initial else "FAIL", "(state changed)")

#     # Click again and verify it returned to the original state
#     label.click()
#     after_second = checkbox.is_selected()
#     print("After second click     :", after_second)
#     print("  ->", "PASS" if after_second == initial else "FAIL", "(back to original state)")
# finally:
#     driver.quit()



"""Exercise 5 - Radio Button Selection (DemoQA 'Gender' radio group)."""
import os
from selenium.webdriver.common.by import By
from common import make_driver
URL = os.environ.get("FORM_URL", "https://demoqa.com/automation-practice-form")
driver = make_driver()
try:
    driver.get(URL)
    # Locate all radio options in the gender group
    radios = driver.find_elements(By.CSS_SELECTOR, "input[name='gender']")
    labels = driver.find_elements(By.CSS_SELECTOR, "label[for^='gender-radio-']")
    names = [l.text for l in labels]
    print("Available options:", names)
    def states():
        return {n: r.is_selected() for n, r in zip(names, radios)}
    print("Initial states   :", states())
    # Select the first option (click its label because the input is hidden)
    labels[0].click()
    print(f"After selecting {names[0]!r}:", states())
    assert radios[0].is_selected(), "first option should be selected"
    # Select a different option
    labels[1].click()
    print(f"After selecting {names[1]!r}:", states())
    assert radios[1].is_selected(), "second option should be selected"
    assert not radios[0].is_selected(), "first option should be deselected"
    selected = [n for n, s in states().items() if s]
    print("Selected now     :", selected)
    print("RESULT:", "PASS - only one option selected in the group" if len(selected) == 1 else "FAIL")
finally:
    driver.quit()
"""Exercise 5 - Radio Button Selection (DemoQA 'Gender' radio group)."""
import os
from selenium.webdriver.common.by import By
from common import make_driver
URL = os.environ.get("FORM_URL", "https://demoqa.com/automation-practice-form")
driver = make_driver()
try:
    driver.get(URL)
    # Locate all radio options in the gender group
    radios = driver.find_elements(By.CSS_SELECTOR, "input[name='gender']")
    labels = driver.find_elements(By.CSS_SELECTOR, "label[for^='gender-radio-']")
    names = [l.text for l in labels]
    print("Available options:", names)
    def states():
        return {n: r.is_selected() for n, r in zip(names, radios)}
    print("Initial states   :", states())
    # Select the first option (click its label because the input is hidden)
    labels[0].click()
    print(f"After selecting {names[0]!r}:", states())
    assert radios[0].is_selected(), "first option should be selected"
    # Select a different option
    labels[1].click()
    print(f"After selecting {names[1]!r}:", states())
    assert radios[1].is_selected(), "second option should be selected"
    assert not radios[0].is_selected(), "first option should be deselected"
    selected = [n for n, s in states().items() if s]
    print("Selected now     :", selected)
    print("RESULT:", "PASS - only one option selected in the group" if len(selected) == 1 else "FAIL")
finally:
    driver.quit()
