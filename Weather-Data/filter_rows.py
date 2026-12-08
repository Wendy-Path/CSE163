import pandas as pd

def filter_rows(df):
    df = df.replace('M', pd.NA)
    df = df.dropna(axis=0)
    return df
    # drop na rows
    

def main():
    print('hi')
    df = pd.read_csv('Weather-Data/combined_temp_GHG_filtered.csv')
    df = filter_rows(df)
    df.to_csv('temp.csv')
    
if __name__ == '__main__':
    main()
