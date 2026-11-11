import json

from plotly.graph_objs import Scattergeo , Layout
from plotly import offline

filename = 'earthquakes/data/eq_data_1_day_m1.json'
with open(filename) as f:
    all_eq_data = json.load(f)

all_eq_dicts = all_eq_data['features']

mags , lons , lats , hovertexts = [] , [] , [] , []
for eq_dict in all_eq_dicts:
    mag = eq_dict['properties']['mag']
    lon = eq_dict['geometry']['coordinates'][0]
    lat = eq_dict['geometry']['coordinates'][1]
    hover_text = eq_dict["properties"]["title"]
    mags.append(mag)
    lons.append(lon)
    lats.append(lat)
    hovertexts.append(hover_text)

#data = [Scattergeo(lon = lons , lat = lats)]
data = [{
    'type': 'scattergeo',
    'lon': lons,
    'lat':lats,
    'text' : hovertexts,
    'marker' : {
        'size' : [ 5*mag for mag in mags],
        'color' : mags,
        'colorscale' : 'Viridis',
        'reversescale' : True,
        'colorbar' : {'title' : 'Magnitude'} 
    }    
}]
my_layout = Layout(title = 'Global earthquakes')
fig = {'data' : data , 'layout' : my_layout}
offline.plot(fig , filename = 'earthquakes/global_earthquakes.html')