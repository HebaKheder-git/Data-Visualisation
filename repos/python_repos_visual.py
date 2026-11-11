import requests

from plotly.graph_objs import Bar, Layout
from plotly import offline

url = 'https://api.github.com/search/repositories?q=language:python&sort=stars'
headers = {'Accept' : 'application/vnd.github.v3+json'}
r = requests.get(url , headers = headers)
response_dict = r.json()
repos_dicts = response_dict['items']

names , stars = [] , []
for repo_dict in repos_dicts:
    name = repo_dict['name']
    star = repo_dict['stargazers_count']
    names.append(name)
    stars.append(star)

data = [{
    'type' : 'bar',
    'x' : names,
    'y' : stars,    
}]

my_layout = {
    'title' : 'Github Repositories Visualisation',
    'xaxis' : {
        'title' : 'Repo Name'
    },
    'yaxis' : {
        'title' : 'Stars'
    }
}

fig = {
    'data' : data,
    'layout' : my_layout
}
offline.plot(fig , filename='repos/repo_visual.html')