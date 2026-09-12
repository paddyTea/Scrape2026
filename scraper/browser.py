# import requests
# import math
from bs4 import BeautifulSoup
# import math
import time

import json

import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
# import pickle
# import csv
options = uc.ChromeOptions()
options.headless = False
driver = uc.Chrome(options=options)  

# driver.get("https://www.coles.com.au")
# html = driver.page_source
# print(len(html))


# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36"
# }

def get_buildID():
    url = "https://www.coles.com.au"

    options = uc.ChromeOptions()
    options.headless = False
    driver = uc.Chrome(options=options)  

    driver.get(url)
    # time.sleep(5)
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
    # print(soup.prettify)
    buildID = NEXT_DATA_dict["buildId"]

    return buildID

buildId = get_buildID()
print(buildId)