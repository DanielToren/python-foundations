import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ["GEMINI_API_KEY"]
url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent"
headers = {"x-goog-api-key": api_key}
history = []

while True:
   question = input("You: ")
   if question == "q":
       break
   history.append({"role": "user", "parts": [{"text": question}]})
   body = {"contents": history}
   response = requests.post(url, headers=headers, json=body)
   data = response.json()
   if response.status_code != 200:
       print("Error:", response.status_code)
       print("The model is busy or something went wrong. Please try again later.")
       break
   answer = data["candidates"][0]["content"]["parts"][0]["text"]
   print("AI:", answer)
   history.append({"role": "model", "parts": [{"text": answer}]})