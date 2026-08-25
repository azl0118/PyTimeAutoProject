# Methods to calculate habits score
# @author Adam Lee

from bs4 import BeautifulSoup
import requests

# imports from python package called BeautifulSoup
# import request.... to make request

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
                  'Chrome/58.0.3029.110 Safari/537.3'}


# header helps run getting the weather from whatever web browser is used.


def weather(city):
    city = city.replace(" ", "+")
    # defines weather and defines variables to input what city you want
    res = requests.get(
        f"https://www.google.com/search?q={city}&oq={city}&aqs=chrome.0.35i39l2j0l4j46j69i60.6128j1j7&sourceid=chrome"
        f"&ie=UTF-8",
        headers=headers)
    # this request where to get the weather info from
    soup = BeautifulSoup(res.text, 'html.parser')
    # defines the package and parse it
    location = soup.select('#wob_loc')[0].getText().strip()
    # defines location and gets info
    time = soup.select('#wob_dts')[0].getText().strip()
    # defines current time by closest hour and get info
    info = soup.select('#wob_dc')[0].getText().strip()
    # defines what kind of weather and get info
    soup.select('#wob_tm')[0].getText().strip()
    # defines temperature and get info

    num = 100
    # total score
    if info == "Mostly cloudy":
        info = 0
        sum1 = num + info
        return sum1
    elif info == "Showers":
        info = -12
        sum2 = num + info
        return sum2
    elif info == "Cloudy":
        info = -8
        sum3 = num + info
        return sum3
    elif info == "Light rain showers":
        info = -8
        sum4 = num + info
        return sum4
    else:
        return num
