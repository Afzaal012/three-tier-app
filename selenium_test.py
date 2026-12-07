
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

options = Options()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=options)

try:
    driver.get("http://127.0.0.1:18081")

    print("Frontend opened successfully")

    WebDriverWait(driver, 20).until(
        lambda d: d.find_element(By.TAG_NAME, "body").text.strip() != ""
    )

    print("PASS: Selenium browser test successful!")

finally:
    driver.quit()
