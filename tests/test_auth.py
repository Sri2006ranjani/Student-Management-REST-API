
import requests

url = "http://127.0.0.1:5000/students"

# Test 1: Without API key
print("TEST 1: Without API Key")

response = requests.get(url)

print("Status Code:", response.status_code)
print("Response:", response.json())


# Test 2: With correct API key
print("\nTEST 2: With Correct API Key")

headers = {
    "X-API-Key": "student123"
}

response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)
print("Response:", response.json())
