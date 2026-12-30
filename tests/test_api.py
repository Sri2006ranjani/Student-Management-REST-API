import requests

url = "http://127.0.0.1:5000/students"

student = {
    "name": "Sriranjani",
    "department": "ECE",
    "marks": 90
}

response = requests.post(url, json=student)

print("Status Code:", response.status_code)
print("Response:", response.json())