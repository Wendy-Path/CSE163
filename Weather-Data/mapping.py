import json
from pathlib import Path

import plotly.express as px
import pandas as pd


def main():
    data_dir = Path(__file__).resolve().parent
    df = pd.read_csv(data_dir / 'temp_GHG_final.csv')

    geojson_path = data_dir.parent / 'WA_counties.json'
    with geojson_path.open(encoding='utf-8') as file:
        wa_geojson = json.load(file)

    fig = px.choropleth(
        df,
        locations='county',
        color='Annual',
        animation_frame='Year',
        geojson=wa_geojson,
        featureidkey='properties.NAME',
    )
    fig.update_geos(fitbounds='locations', visible=False)
    fig.show()


if __name__ == '__main__':
    main()