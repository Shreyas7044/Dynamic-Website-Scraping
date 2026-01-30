from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup

# Step 1: Set Chrome options
chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.6778.265 Safari/537.36"
)

# Step 2: Initialize WebDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)

try:
    # Step 3: Open target webpage
    url = "https://www.naukrigulf.com/top-jobs-by-designation"
    driver.get(url)

    # Step 4: Wait for dynamic content
    WebDriverWait(driver, 30).until(
        EC.presence_of_element_located((By.CLASS_NAME, "soft-link"))
    )

    # Step 5: Get page source and parse HTML
    html = driver.page_source
    soup = BeautifulSoup(html, "html.parser")

    # Step 6: Extract top 10 job profiles
    job_profiles = soup.find_all("a", class_="soft-link darker")

    print("Top Job Profiles:")
    for i, job in enumerate(job_profiles[:10], start=1):
        print(f"{i}. {job.text.strip()}")

finally:
    # Step 7: Close WebDriver
    driver.quit()