import requests

url = 'https://api.github.com/rate_limit'
headers = {'Accept' : 'application/vnd.github.v3+json'}
response = requests.get(url, headers= headers)
print(f"status code: {response.status_code}")
response_dict = response.json()
print(response_dict)