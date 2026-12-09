import requests

url = 'https://api.github.com/search/repositories?q=language:python&sort=stars'
headers = {'Accept': 'application/vnd.github.v3+json'}
response = requests.get(url , headers = headers)
print(f"status code: {response.status_code}")
response_dict = response.json()
print(response_dict.keys())
print(f"Total number of repositories = {response_dict['total_count']}")
repositories = response_dict['items']
print(f"Repositories returned: {len(repositories)}")
repo = repositories[0]
print(f"\nKeys: {len(repo)}")
for key in repo.keys():
    print(key)

print('Selected information for each repository: ')
for repo in repositories:
    print(f"\nName: {repo['name']}")
    print(f"Owner: {repo['owner']['login']}")
    print(f"Stars: {repo['stargazers_count']}")
    print(f"Repository: {repo['html_url']}")
    print(f"Created: {repo['created_at']}")
    print(f"Updated: {repo['updated_at']}")
    print(f"Description: {repo['description']}")