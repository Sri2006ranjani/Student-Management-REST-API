
import requests

url = "http://127.0.0.1:5000/students"

headers = {
    "X-API-Key": "student123"
}

# Test 1: Valid student data
valid_student = {
    "name": "Sriranjani",
    "department": "ECE",
    "marks": 95
}

response = requests.post(url, json=valid_student, headers=headers)

print("TEST 1: Valid Student Data")
print("Status Code:", response.status_code)
print("Response:", response.json())


# Test 2: Invalid marks
invalid_student = {
    "name": "Kavya",
    "department": "ECE",
    "marks": 150
}

response = requests.post(url, json=invalid_student, headers=headers)

print("\nTEST 2: Invalid Student Marks")
print("Status Code:", response.status_code)
print("Response:", response.json())


# Test 3: Missing department
missing_student = {
    "name": "Arun",
    "marks": 80
}

response = requests.post(url, json=missing_student, headers=headers)

print("\nTEST 3: Missing Department")
print("Status Code:", response.status_code)
print("Response:", response.json())
