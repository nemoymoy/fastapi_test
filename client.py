import requests

# data = requests.post(url='http://127.0.0.1:8000/api/v1/todo', json={'title': 'todo', 'important': True})
# print(data.status_code)
# print(data.json())

data = requests.get(url='http://127.0.0.1:8000/api/v1/todo/1')
print(data.status_code)
print(data.json())

# data = requests.delete(url='http://127.0.0.1:8000/api/v1/todo/1')
# print(data.status_code)
# print(data.json())