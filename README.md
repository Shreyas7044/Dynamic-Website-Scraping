# Scraping Dynamic Websites Using Selenium and BeautifulSoup

Many modern websites load content dynamically using JavaScript. This means the data is not available in the initial HTML source and cannot be scraped using `requests` and `BeautifulSoup` alone.

This project demonstrates how to scrape dynamically loaded job profile links from the **Top Jobs by Designation** page on Naukri Gulf using **Selenium** and **BeautifulSoup**.

---

## 🚀 Why Selenium?

- JavaScript-rendered content loads after page load
- Selenium simulates a real browser
- Executes JavaScript automatically
- Provides access to fully loaded HTML

---

## 🛠 Tools & Libraries Used

- **Selenium** – Browser automation
- **BeautifulSoup** – HTML parsing
- **webdriver-manager** – Automatic ChromeDriver management
- **Google Chrome** – Browser used by Selenium

---

## 🧩 Step-by-Step Scraping Process
Step 1: Import Required Libraries
Selenium handles browser automation, while BeautifulSoup parses HTML content.

Step 2: Configure Chrome Options
Runs Chrome in headless mode
Disables GPU
Uses a real browser user-agent

Step 3: Initialize WebDriver
webdriver-manager automatically downloads the correct ChromeDriver version.

Step 4: Open Target Webpage
Selenium opens the Naukri Gulf page and loads dynamic content.

Step 5: Wait for JavaScript Content
The script waits until job links are loaded using WebDriverWait.

Step 6: Parse Page Source
The fully rendered HTML is passed to BeautifulSoup.

Step 7: Extract Job Profiles
Top 10 job profile titles are extracted and printed.

Step 8: Close Browser
The WebDriver is closed to free system resources.

---

## 📸 Screenshot
![Application Screenshot](Dynamic-Website-Scraping/screenshot.png)

---

## ⚠️ Notes
- Ensure Google Chrome is installed.
- Website structure may change over time.
- Use responsibly and respect website terms.
