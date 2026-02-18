import requests

API_KEY = "AIzaSyCE58bf7zMiC0_ayzZ-0pWvwqxj6Guhycs"

url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={API_KEY}"

data = {
    "contents": [{
        "parts": [{"text": "How are you? My name is Devid. What about you?"}]
    }]
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response:")
print(response.text)
