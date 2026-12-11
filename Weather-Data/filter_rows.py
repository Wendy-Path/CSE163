import pandas as pd

def filter_rows(df):
    df = df.replace('M', pd.NA)
    df = df.dropna(axis=0)
    return df
    # drop na rows
    
def average_counties_by_year(df):
    df = df.groupby(['county', 'Year'], as_index=False).agg({
        'Annual': 'mean',
        'County Emissions (MTCO2e)': 'first',
    })
    return df

def main():
    print('hi')

    df = pd.read_csv('Weather-Data/temp_GHG_final.csv')
    #df = filter_rows(df)
    df = average_counties_by_year(df)
    df.to_csv('new_temp.csv')

    
if __name__ == '__main__':
    main()
