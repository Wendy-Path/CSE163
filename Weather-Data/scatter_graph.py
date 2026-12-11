import mathplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import plotly.express as px
from pathlib import Path

def main():
    print('hi')
    data_dir = Path(__file__).resolve().parent
    df = pd.read_csv(data_dir / 'new_temp.csv')
    fig = df.plot(x="Annual", y="County Emissions (MTCO2e)", kind="scatter", c="county", colormap="viridis", figsize=(10, 6))
    fig.show()
    '''
        
    fig = px.scatter(df, x="County Emissions (MTCO2e)", y="Annual", animation_frame="Year", animation_group="county",
               color="county", hover_name="county")
           #log_x=True, size_max=55, range_x=[100,100000], range_y=[25,90])
    fig.show()
    '''

if __name__ == '__main__':
    main()

