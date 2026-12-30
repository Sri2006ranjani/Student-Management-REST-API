
import requests

url = "http://127.0.0.1:5000/students/1"

updated_student = {
    "name": "Sriranjani",
    "department": "ECE",
    "marks": 95
}

response = requests.put(url, json=updated_student)

print("Status Code:", response.status_code)
print("Response:", response.json())
