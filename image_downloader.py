import requests
from bs4 import BeautifulSoup
import os

search = input("Enter image name to download: ")
limit = int(input("How many images do you want to download? "))

url = "https://www.google.com/search?q=" + search + "&tbm=isch"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

images = soup.find_all("img")

# Folder create
folder = search.replace(" ", "_")
if not os.path.exists(folder):
    os.mkdir(folder)

count = 0

for img in images:
    try:
        img_url = img.get("src")

        if img_url and img_url.startswith("http"):
            img_data = requests.get(img_url).content

            with open(f"{folder}/{search}_{count+1}.jpg", "wb") as f:
                f.write(img_data)

            count += 1
            print(f"Downloaded {count}/{limit}")

        if count == limit:
            break

    except:
        pass

print("✅ Images downloaded successfully!")


