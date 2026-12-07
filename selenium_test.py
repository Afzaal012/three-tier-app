
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = Options()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

service = Service("/usr/bin/chromedriver")

driver = webdriver.Chrome(
    service=service,
    options=options
)

try:
    driver.get("http://127.0.0.1:18081")

    print("Frontend opened successfully")

    button = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(., 'Load Students')]")
        )
    )

    button.click()

    WebDriverWait(driver, 20).until(
        lambda d: "Ali Hassan" in d.page_source
        and "Sara Ahmed" in d.page_source
    )

    print("PASS: Selenium UI test successful!")

finally:
    driver.quit()
