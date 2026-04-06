import requests

# GET Request
print("=== GET Request ===")
response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
print("Status:", response.status_code)
print("Data:", response.json())

# POST Request
print("\n=== POST Request ===")
data = {"title": "Mon Post", "body": "Contenu du post", "userId": 1}
response = requests.post("https://jsonplaceholder.typicode.com/posts", json=data)
print("Status:", response.status_code)
print("Data:", response.json())

# Timeout
print("\n=== Timeout ===")
try:
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=5)
    print("✅ Succès!")
except requests.exceptions.Timeout:
    print("❌ Timeout!")