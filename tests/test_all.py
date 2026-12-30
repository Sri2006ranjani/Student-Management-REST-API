
import requests

url = "http://127.0.0.1:5000"
headers = {"X-API-Key": "student123"}

# Test 1: Check API
response = requests.get(url + "/")
print("API STATUS:", response.status_code)

# Test 2: Authentication
response = requests.get(url + "/students")
print("AUTHENTICATION:", response.status_code)

# Test 3: Add student
student = {
    "name": "Sriranjani",
    "department": "ECE",
    "marks": 95
}

response = requests.post(
    url + "/students",
    json=student,
    headers=headers
)
print("ADD STUDENT:", response.status_code)

student_id = response.json()["student_id"]

# Test 4: View students
response = requests.get(url + "/students", headers=headers)
print("VIEW STUDENTS:", response.status_code)
print("DATA:", response.json())

# Test 5: Update student
updated_student = {
    "name": "Sriranjani",
    "department": "ECE",
    "marks": 98
}

response = requests.put(
    f"{url}/students/{student_id}",
    json=updated_student,
    headers=headers
)
print("UPDATE STUDENT:", response.status_code)

# Test 6: Delete student
response = requests.delete(
    f"{url}/students/{student_id}",
    headers=headers
)
print("DELETE STUDENT:", response.status_code)

# Test 7: Invalid marks
invalid_student = {
    "name": "Test",
    "department": "ECE",
    "marks": 150
}

response = requests.post(
    url + "/students",
    json=invalid_student,
    headers=headers
)
print("VALIDATION:", response.status_code)

print("\nALL TESTS COMPLETED!")
