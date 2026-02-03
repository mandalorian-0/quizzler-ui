import requests
from typing import Dict

URL: str = "https://opentdb.com/api.php?"

parameters: Dict[str, str] = {
    "amount": 10,
    "category": 18,
    "difficulty": "medium",
    "type": "boolean"
}

try:
    response = requests.get(URL, params=parameters)
    response.raise_for_status()
    data = response.json()
    
    question_data = data["results"]
except Exception as error:
    print(f"An error happened... {error}")