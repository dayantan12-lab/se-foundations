import requests
from pathlib import Path 



# payload = {'page': 2, 'count': 25}
# r = requests.get('https://httpbin.org/get', params=payload)

# # print(r.ok) # client and server errors return false

# print(r.headers)


r = requests.get("https://api.github.com/users/no-such-user-98765xyz", timeout=5)
# print(r.json()["name"])
print(r.status_code)
print(r.json())

# print(r.headers) # response headers 

