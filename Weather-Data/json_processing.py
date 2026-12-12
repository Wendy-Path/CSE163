"""
Wendy Barben
CSE 163
This program processes the json file for counties in the US into a json
file for counties in Washington
"""

import json
from pathlib import Path
import pandas as pd

json_file = Path(__file__).with_name('gz_2010_us_050_00_5m.json')


def json_to_df(path):
    """
    this function converts the json file into a pandas dataframe
    """
    with path.open('r', encoding='latin-1') as file:
        geojson = json.load(file)

    return pd.DataFrame(geojson['features'])


def filter_wa(df):
    """
    this function filters the dataframe to only include counties in Washington
    """
    return df[df['properties'].apply(lambda properties: properties['STATE'] == '53')]


def df_to_json(df):
    """
    this function converts the dataframe into a json file
    """
    output_path = Path(__file__).resolve().parents[1] / 'WA_counties.json'
    serialized = json.dumps({
        'type': 'FeatureCollection',
        'features': df.to_dict('records'),
    }, indent=2)
    output_path.write_text(serialized, encoding='utf-8')
    return serialized


def main():
    df = json_to_df(json_file)
    df_to_json(filter_wa(df))


if __name__ == '__main__':
    main()
