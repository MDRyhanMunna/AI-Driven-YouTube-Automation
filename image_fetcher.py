import requests
import os

def download_images(scenes):
    folder = "assets"

    if not os.path.exists(folder):
        os.makedirs(folder)

    # Clear old images
    for file in os.listdir(folder):
        if file.endswith(".jpg"):
            os.remove(os.path.join(folder, file))

    for i in range(len(scenes)):
        url = f"https://picsum.photos/800/600?random={i}"

        img = requests.get(url).content

        with open(f"{folder}/img{i}.jpg", "wb") as f:
            f.write(img)

        print(f"Downloaded img{i}.jpg")