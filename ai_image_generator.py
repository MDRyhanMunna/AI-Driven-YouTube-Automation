import requests
import os
import urllib.parse

def generate_images(scenes):
    folder = "assets"

    # Create folder if not exists
    if not os.path.exists(folder):
        os.makedirs(folder)

    # 🧹 Remove old images
    for file in os.listdir(folder):
        if file.endswith(".jpg"):
            os.remove(os.path.join(folder, file))

    # 🎭 Define consistent character
    character = "a young man, 25 years old, realistic face"

    # 🎨 Generate images
    for i, scene in enumerate(scenes):
        prompt = f"""
{character},
cinematic movie scene,
ultra realistic,
dramatic lighting,
depth of field,
film grain,
soft shadows,
4k,
same character in every scene,
{scene}
"""

        print(f"🎨 Generating image {i}...")

        try:
            # ✅ Encode prompt safely
            encoded_prompt = urllib.parse.quote(prompt)

            # 🔥 Pollinations API (NO API KEY)
            url = f"https://image.pollinations.ai/prompt/{encoded_prompt}"

            response = requests.get(url)

            if response.status_code == 200:
                file_path = f"{folder}/img{i}.jpg"

                with open(file_path, "wb") as f:
                    f.write(response.content)

                print(f"✅ Saved img{i}.jpg")
            else:
                print(f"❌ Failed image {i} | Status:", response.status_code)

        except Exception as e:
            print("❌ Error:", e)