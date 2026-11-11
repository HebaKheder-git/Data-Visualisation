import requests

url = 'https://api.github.com/search/repositories?q=language:python&sort=stars'
headers = {'Accept' : 'application/vnd.github.v3+json'}
r = requests.get(url , headers = headers)
print(f"\n Status Code: {r.status_code}")
response_dict = r.json()
#print(f" Item keys: {response_dict.keys()}")
print(f"\n Number of total repositories: {response_dict['total_count']}")
print(f"\n Are the results incomplete? {response_dict['incomplete_results']}")

repos_dicts = response_dict['items']
print(f"\n the repositories returned are: {len(repos_dicts)}")
print(f"\n The key info of each repository are: ")

#repo_dict = repos_dicts[0]
#for key in repo_dict.keys():
#    print(key)

print(f"\n \n Selected information about each repo: ")
for repo_dict in repos_dicts:
    print(f"Name: {repo_dict['name']}")
    print(f"Owner: {repo_dict['owner']['login']}")
    print(f"Stars: {repo_dict['stargazers_count']}")
    print(f"Repository: {repo_dict['html_url']}")
    print(f"Created at: {repo_dict['created_at']}")
    print(f"Updated at: {repo_dict['updated_at']}")
    print(f"Description: {repo_dict['description']}")