import requests

# data = requests.post(url='http://127.0.0.1:8000/api/v1/todo', json={'title': 'todo', 'important': True})
# print(data.status_code)
# print(data.json())

# data = requests.get(url='http://127.0.0.1:8000/api/v1/todo/1')
# print(data.status_code)
# print(data.json())

# data = requests.delete(url='http://127.0.0.1:8000/api/v1/todo/1')
# print(data.status_code)
# print(data.json())


data = requests.post("http://127.0.0.1:8000/api/v1/user",
                     json={"name": "admin1", "password": "1234"})
print(data.status_code)
print(data.json())

data = requests.post("http://127.0.0.1:8000/api/v1/login",
                     json={"name": "admin1", "password": "1234"}
                     )

print(data.status_code)
print(data.json())

token = data.json()["token"]

data = requests.post(
    "http://127.0.0.1:8000/api/v1/todo", json={"title": "new_todo", "important": True},
    headers={"x-token": token}
)
print(data.status_code)
print(data.json())

data = requests.get("http://127.0.0.1:8000/api/v1/todo/1",
                    headers={"x-token": token}
                    )
print(data.status_code)
print(data.json())