import requests
import urllib.parse

def generate_image(topic):
    prompt = f"high quality educational diagram of {topic}"
    encoded_prompt = urllib.parse.quote(prompt)

    url = f"https://image.pollinations.ai/prompt/{encoded_prompt}"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            file_path = "generated_image.png"
            with open(file_path, "wb") as f:
                f.write(response.content)
            return file_path
        else:
            print("Image fetch failed:", response.status_code)
            return None

    except Exception as e:
        print("Error:", e)
        return None