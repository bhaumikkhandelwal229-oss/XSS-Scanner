from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_dom_xss(url, payload):
    driver = webdriver.Chrome()

    try:
        driver.get(url)
        time.sleep(2)

        inputs = driver.find_elements(By.TAG_NAME, "input")

        for input_box in inputs:
            input_box.send_keys(payload)
            input_box.submit()
            time.sleep(2)

            if payload in driver.page_source:
                print("[DOM XSS Found]")
                print(url)

    except:
        pass

    driver.quit()