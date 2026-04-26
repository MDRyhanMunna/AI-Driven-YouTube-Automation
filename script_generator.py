import requests

def generate_script(topic):
    url = "http://localhost:11434/api/generate"

    prompt = f"""
Write a short viral story for YouTube Shorts about: {topic}

Rules:
- Start with a strong HOOK (first line very engaging)
- Make it emotional or surprising
- Use very short sentences (5–10 words max)
- Each sentence on a new line
- No "Host:", no instructions, no stage directions
- No brackets like (scene), no timestamps
- Keep it under 60 seconds
- End with a powerful or emotional line
"""

    try:
        response = requests.post(url, json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        })

        data = response.json()

        if "response" in data:
            return data["response"]
        else:
            print("❌ No response from AI")
            return "He had nothing. Everything changed one day."

    except Exception as e:
        print("❌ Error:", e)
        return "He had nothing. Everything changed one day."