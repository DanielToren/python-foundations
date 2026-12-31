import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ["GEMINI_API_KEY"]
url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent"
headers = {"x-goog-api-key": api_key}

while True:
    body = {
        "contents": [
            {"parts": [{"text": input("Ask a question: | or type 'q' to quit: ")}]}
        ]
    }
    if body["contents"][0]["parts"][0]["text"].lower() == "q":
        break
    else:
        response = requests.post(url, headers=headers, json=body)
        data = response.json()
        answer = data["candidates"][0]["content"]["parts"][0]["text"]
    print(answer)


