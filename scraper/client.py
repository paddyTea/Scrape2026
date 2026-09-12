from browser import get_buildID
import requests
import math


buildID = get_buildID()
print(buildID)


headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36"
}


url = f"https://www.coles.com.au/_next/data/{buildID}/en/browse/meat-seafood.json?slug=meat-seafood"

html = requests.get(url, headers=headers)

print(html.status_code)
# print(html.text)
data = html.json()

noOfResults = data["pageProps"]["searchResults"]["noOfResults"]
pageSize = data["pageProps"]["searchResults"]["pageSize"]
NumOfPage = math.ceil(noOfResults/pageSize)