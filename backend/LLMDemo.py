
import os
import json
import urllib.request
import urllib.error
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

print("===== AI TUTOR USING GEMINI =====")

question = input("\nEnter your question: ")

url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash:generateContent"

payload = {
    "contents": [
        {
            "parts": [
                {"text": question}
            ]
        }
    ]
}

data = json.dumps(payload).encode("utf-8")

request = urllib.request.Request(
    url,
    data=data,
    headers={
        "Content-Type": "application/json",
        "x-goog-api-key": api_key
    },
    method="POST"
)

try:
    with urllib.request.urlopen(request, timeout=60) as response:
        result = json.loads(response.read().decode("utf-8"))

    answer = result["candidates"][0]["content"]["parts"][0]["text"]

    print("\n===== GEMINI RESPONSE =====")
    print(answer)

except urllib.error.HTTPError as e:
    print("API Error:", e.code)
    print(e.read().decode("utf-8"))

except urllib.error.URLError as e:
    print("Connection Error:", e.reason)

except (KeyError, IndexError, ValueError) as e:
    print("Response Error:", e)

