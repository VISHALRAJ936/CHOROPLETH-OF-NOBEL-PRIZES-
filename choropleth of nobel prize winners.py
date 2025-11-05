import json
import plotly.express as px
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import requests
country=json.load(open(r"C:\Users\VISHAL RAJ\OneDrive\Pictures\NOBEL PROJECT\countries_of_world.geojson",'r',encoding='utf-8'))
print(country['features'][1])
df=pd.read_csv(r"C:\Users\VISHAL RAJ\OneDrive\Desktop\MBA RESEARCH\IIM INTERNSHIP\NOBELPRIZE_PROJECT\Nobel+Prize+Analysis+Start\nobel_prize_data.csv")
print(df)
countries_id_map = {}
for feature in country['features']:
    # Getting the name and ISO code from properties
    name = feature['properties']['name']
    iso_code = feature['properties']['ISO3166-1-Alpha-2']
    
    # Maping country name to ISO code
    countries_id_map[name] = iso_code
df['iso_code'] = df['birth_country_current'].map(countries_id_map)
df['iso_code'] = df['iso_code'].fillna('UNKNOWN')
print(df)
# Aggregate laureates by ISO code (drop UNKNOWN/NaN)
counts = (
    df.loc[~df['iso_code'].isin(['UNKNOWN', pd.NA, None])]
      .groupby('iso_code')
      .size()
      .reset_index(name='laureate_count')
)

print('Top countries by laureate count:\n', counts.sort_values('laureate_count', ascending=False).head())
counts['Scale'] = np.log10(counts['laureate_count'] + 10)
fig = px.choropleth(
    counts,
    locations='iso_code',
    color='Scale',  
    geojson=country,
    featureidkey='properties.ISO3166-1-Alpha-2',
    projection='natural earth',
    color_continuous_scale='Viridis',
    title='Number of Nobel Laureates Across Different Countries',
    hover_data=['laureate_count']  
)

fig.update_geos(fitbounds="locations", visible=False)
if fig.data and hasattr(fig.data[0], 'colorbar'):
    try:
        fig.data[0].colorbar.title = 'log10(count+1)'
    except Exception:
        pass
fig.show()
out_html = r"c:\Users\VISHAL RAJ\OneDrive\Desktop\MBA RESEARCH\IIM INTERNSHIP\NOBELCODE\nobel_choropleth.html"
fig.write_html(out_html)
print(f'Choropleth saved to: {out_html}')