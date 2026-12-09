import requests
import json

url = 'https://hacker-news.firebaseio.com/v0/item/19155826.json'
response = requests.get(url)
print(f"Status Code: {response.status_code}")
response_dict = response.json()
filename = "dealing_with_apis/hacker_news_story.json"
with open(filename, 'w') as f:
    json.dump(response_dict, f, indent=4)


    