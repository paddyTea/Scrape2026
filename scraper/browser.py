import time
import json
import undetected_chromedriver as uc

from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = uc.ChromeOptions()
options.headless = False

def get_buildID():
    url = "https://www.coles.com.au"

    options = uc.ChromeOptions()
    options.headless = False
    driver = uc.Chrome(options=options)  

    driver.get(url)
    WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.ID, "__NEXT_DATA__"))
    )
    html = driver.page_source
    try:
        driver.quit()
    except:
        pass

    soup = BeautifulSoup(html, 'html.parser')
    tag = soup.find("script", {"id": "__NEXT_DATA__"})
    NEXT_DATA_dict = json.loads(tag.string)
    buildID = NEXT_DATA_dict["buildId"]
    print(buildID)
    return buildID
