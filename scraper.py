from datetime import date,timedelta
import urllib.request
from bs4 import BeautifulSoup as bs
from rad import Bike
import json
import smtplib


fp = urllib.request.urlopen("https://www.kleinanzeigen.de/s-preis::2900/canyon-ultimate-m/k0")
mybytes = fp.read()

html = mybytes.decode("utf8")
fp.close()

soup = bs(html, 'html.parser')

bikesList = soup.find_all("li", {"class": "ad-listitem"})
data = []
for bike in bikesList:
    divTop = bike.find("div", class_ = "aditem-main--top")
    divMiddle = bike.find("div", class_ = "aditem-main--middle")
    try:
        location = divTop.find("div", class_ = "aditem-main--top--left").get_text().strip()

        datum = divTop.find("div", class_ = "aditem-main--top--right").get_text().strip()
        if "Heute" in datum:
            datum = date.today().strftime('%d.%m.%Y')
        elif "Gestern" in datum:
            datum = (date.today() - timedelta(days = 1)).strftime('%d.%m.%Y')

        title = divMiddle.a.get_text()

        price = divMiddle.find("div", class_ = "aditem-main--middle--price-shipping").p.get_text().strip()

        link = "https://www.kleinanzeigen.de" + divMiddle.find("a", class_ = "ellipsis")['href']

        bike = Bike(title,price,location,datum,link)
        data.append(bike)
    except Exception as e:
        print(e)
        continue

for bike in data:
    with open("data.json", "r+") as f:
        file_data = json.load(f)
        bike_dict = {
            "title": bike.title,
            "price": bike.price,
            "location": bike.location,
            "date": bike.date,
            "link": bike.link
        }
        already_exists = any(element.get("link") == bike.link for element in file_data["elements"])
        if not already_exists:
            file_data["elements"].append(bike_dict)
            f.seek(0)
            json.dump(file_data, f, indent=4)
            f.truncate()
            print(f"new bike was found '${bike.title}'")
s = smtplib.SMTP('smtp.gmail.com', 587)
s.starttls()
s.login('kleinanzeigenscraper@gmail.com','oxbc mztk kzxm yszx ')
message = "welcome to the kleinanzeigen bot!"
s.sendmail('kleinanzeigenscraper@gmail.com', 'lisson.luc@gmail.com',message)
s.quit()
#next: send mail
#host on pi