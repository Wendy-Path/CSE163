"""
Wendy Barben
CSE 163
This program filters the rows of the csv file with temperature 
(or precipitation) and GHG data to remove rows that does not have
data, then averages the temperature (or precipitation) data for
each county by year.
"""
import pandas as pd

def filter_rows(df):
    """
    this function removes the rows that has missing data
    """
    df = df.replace('M', pd.NA)
    df = df.replace('T', pd.NA)
    df = df.dropna(axis=0)
    return df
    # drop na rows
    
def average_counties_by_year(df):
    """
    this function averages the temperature (or precipitation) data for each county by year
    """
    df['Annual'] = pd.to_numeric(df['Annual'], errors='coerce')
    df = df.groupby(['county', 'Year'], as_index=False).agg({
        'Annual': 'mean',
        'County Emissions (MTCO2e)': 'first',
    })
    return df

def main():
    print('hi')
    # code is commented out bc its toggled and doesnt need to be run again
    #df = pd.read_csv('Weather-Data/temp_GHG_final.csv')
    df = pd.read_csv('Weather-Data/combined_prec_GHG_filtered.csv')
    df = filter_rows(df)
    df = average_counties_by_year(df)
    df.to_csv('new_prec.csv')

    
if __name__ == '__main__':
    main()
