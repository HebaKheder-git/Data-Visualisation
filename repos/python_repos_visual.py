import requests

from plotly.graph_objs import Bar, Layout
from plotly import offline

url = 'https://api.github.com/search/repositories?q=language:python&sort=stars'
headers = {'Accept' : 'application/vnd.github.v3+json'}
r = requests.get(url , headers = headers)
response_dict = r.json()
repos_dicts = response_dict['items']

links , stars , labels = [] , [] , []
for repo_dict in repos_dicts:
    name = repo_dict['name']
    repo_url = repo_dict['html_url']
    link = f"<a href='{repo_url}'>{name}</a>"
    star = repo_dict['stargazers_count']
    owner = repo_dict['owner']['login']
    description = repo_dict['description']
    label = f"{owner}<br />{description}"
    links.append(link)
    stars.append(star)
    labels.append(label)

data = [{
    'type' : 'bar',
    'x' : links,
    'y' : stars,
    'marker' : {
        'color' : 'rgb(60 , 100 , 150)',
        'line' : {
            'width' : 1.5,
            'color' : 'rgb(25 , 25 , 25)'
        }
    },
    'opacity' : 0.6,
    'hovertext' : labels
}]

my_layout = {
    'title' : {
        'text' : 'Github Repositories Visualisation',
        'font' : {
            'size' : 28
        }
    },
    'xaxis' : {
        'title' : {
            'text' : 'Repositories',
            'font' : {
                'size' : 24
            }
        },
        'tickfont' : {'size' : 14}
    },
    'yaxis' : {
        'title' : {
            'text' : 'Stars',
            'font' : {
                'size' : 24
            }
        },
        'tickfont' : {'size' : 14}
    }
}

fig = {
    'data' : data,
    'layout' : my_layout
}
offline.plot(fig , filename='repos/repo_visual.html')