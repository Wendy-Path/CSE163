"""
Wendy Barben
CSE 163
This program creates an animated map graph of the precipitation
data and GHG data for each county in Washington by year.
"""
import json
from pathlib import Path
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

def county_centers(geojson):
    """
    Calculate the center coordinates for each county in the geojson.
    """
    centers = {}
    for feature in geojson['features']:
        geometry = feature['geometry']
        if geometry['type'] == 'MultiPolygon':
            polygons = geometry['coordinates']
        else:
            polygons = [geometry['coordinates']]
        points = []

        for polygon in polygons:
            for ring in polygon:
                for point in ring:
                    points.append(point)
        centers[feature['properties']['NAME']] = (
            sum(point[0] for point in points) / len(points),
            sum(point[1] for point in points) / len(points),
        )
    return centers

def main():
    data_dir = Path(__file__).resolve().parent
    df = pd.read_csv(data_dir / 'new_prec.csv')
    geojson_path = data_dir.parent / 'WA_counties.json'
    with geojson_path.open(encoding='utf-8') as file:
        wa_geojson = json.load(file)
    #fig = make_subplots(rows=1, cols=2)
    fig1 = px.choropleth(
        df,
        locations='county',
        color='Annual',
        color_continuous_scale='reds',
        animation_frame='Year',
        geojson=wa_geojson,
        featureidkey='properties.NAME',
        range_color=[0, 0.5],
    )
    #fig.update_traces(marker_opacity=0.7, selector=dict(type='choropleth'))
    fig1.update_geos(fitbounds='locations', visible=False)

    centers = county_centers(wa_geojson)
    df['longitude'] = df['county'].map(lambda county: centers[county][0])
    df['latitude'] = df['county'].map(lambda county: centers[county][1])
        
    fig2 = px.scatter_geo(
        df,
        lat='latitude',
        lon='longitude',
        locations='county',
        size='County Emissions (MTCO2e)',
        animation_frame='Year',
        geojson=wa_geojson,
        featureidkey='properties.NAME',
        )
    
    #fig.update_traces(marker_opacity=0.5, selector=dict(type='choropleth'))
    #fig.update_geos(fitbounds='locations', visible=False)
    fig1.add_traces(fig2.data)
    emissions_frames = {frame.name: frame for frame in fig2.frames}
    combined_frames = []
    for temperature_frame in fig1.frames:
        frame_data = []
        for trace in temperature_frame.data:
            frame_data.append(trace)
        emissions_frame = emissions_frames[temperature_frame.name]
        for trace in emissions_frame.data:
            frame_data.append(trace)
        combined_frame = go.Frame(
            name=temperature_frame.name,
            data=frame_data,
            traces=(0, 1),
        )
        combined_frames.append(combined_frame)
    fig1.frames = tuple(combined_frames)
    fig1.show()

if __name__ == '__main__':
    main()