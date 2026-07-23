import os
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

APP_ID = os.getenv("APP_ID")
API_KEY = os.getenv("API_KEY")
AGE = 37
GENDER = "male"
HEIGHT_CM = 182
WEIGHT_KG = 70
SHEETY_USERNAME = os.getenv("SHEETY_USERNAME")
SHEETY_PASSWORD = os.getenv("SHEETY_PASSWORD")

sheety_endpoint = os.getenv("SHEETY_ENDPOINT")
nutrition_endpoint = "https://app.100daysofpython.dev"
today = datetime.now()

query = input("Tell me which you did today: ")

header = {
    "Content-Type": "application/json",
    "x-app-id": APP_ID,
    "x-app-key": API_KEY
}

exercise_config = {
    "query": query,
    "weight_kg": WEIGHT_KG,
    "height_cm": HEIGHT_CM,
    "age": AGE,
    "gender": GENDER
}

exercise_endpoint = f"{nutrition_endpoint}/v1/nutrition/natural/exercise"

response = requests.post(url=exercise_endpoint, json=exercise_config, headers=header)
response_data = response.json()

today_date = today.strftime("%d/%m/%Y")
current_time = today.strftime("%X")


for exercise in response_data["exercises"]:
    row_content = {
        "workout": {
            "date": today_date,
            "time": current_time,
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"]
        }
    }

sheety_response = requests.post(
    url=sheety_endpoint, 
    json=row_content,
    auth=(SHEETY_USERNAME, SHEETY_PASSWORD)
    )
print(sheety_response.text)
