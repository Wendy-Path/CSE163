import json
from pathlib import Path

import pandas as pd

json_file = Path(__file__).with_name('gz_2010_us_050_00_5m.json')


def json_to_df(path):
    with path.open('r', encoding='latin-1') as file:
        geojson = json.load(file)

    return pd.json_normalize(geojson['features'])

def filter_wa(df):
    return df[df['properties.STATE'] == '53']


def df_to_json(df):
    return df.to_json('WA_counties.json', orient='records', indent=2)

def main():
    df = json_to_df(json_file)
    df = filter_wa(df)
    print(type(df_to_json(df)))
    #print(df.head())


if __name__ == '__main__':
    main()