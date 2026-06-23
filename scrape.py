import selenium.webdriver as webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from bs4 import BeautifulSoup


def scrape_website(website):
  print("Launching chrome browser...")

  chrome_driver_path = "./chromedriver.exe"

  options = webdriver.ChromeOptions()
  driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

  try:
    driver.get(website)
    print("Website loaded successfully!")
    time.sleep(10)
    html = driver.page_source
    return html
  finally:
    driver.quit()

def extract_body_content(html_content):
  soup = BeautifulSoup(html_content, 'html.parser')
  body_content= soup.body
  if body_content:
    return str(body_content)
  return "Error has occured"


def clean_body_content(body_content):
  soup = BeautifulSoup(body_content, 'html.parser')
  for script_or_style in soup.find_all(["script", "style"]):
    script_or_style.extract()
  
  cleaned_content = soup.get_text(separator="\n")
  cleaned_content = "\n".join(line.strip()for line in cleaned_content.splitlines() if line.strip())

  return cleaned_content

def split_dom_content(dom_content, max_length = 6000):
  return [ dom_content[i: i + max_length] for i in range(0, len(dom_content), max_length) ]