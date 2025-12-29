import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("API_KEY")

HEADRES = {
    "Authorization": f"Bearer {api_key}"
}

response = requests.get("https://api.example.com/sata",headers=headers)
print(response.json())