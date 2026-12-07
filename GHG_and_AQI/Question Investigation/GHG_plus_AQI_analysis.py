import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

GHG_plus_AQI = "GHG_plus_AQI.csv"

def plot_yearly_emissions_and_aqi(df: pd.DataFrame):
    fig, axes = plt.subplots(5, 3, figsize=(15, 18),
                            sharex=True, sharey=True)

    df = df.set_index("Year")

    for year in range(2012, 2025):
        yearly_data = df.loc[year]
        x = yearly_data["Selected GHG Emissions (MTCO2e)"]
        y = yearly_data["Median AQI"]

        i = year - 2012
        ax = axes[i // 3, i % 3]

        ax.scatter(x, y)
        ax.set_xscale("log")

        ax.set_title(str(year))
        ax.set_xlabel("Selected GHG Emissions (MTCO2e)")
        ax.set_ylabel("Median AQI")

    fig.delaxes(axes[4, 1])
    fig.delaxes(axes[4, 2])

    plt.tight_layout()
    plt.show() 

def plot_percentile_heatmap(df: pd.DataFrame) -> None:
    heatmap_data = df.pivot(index="County", columns="Year", values="Percentile Difference")
    sns.heatmap(heatmap_data, cmap="RdBu_r",
                center=0, vmin=-100, vmax=100)
    plt.show()

def plot_average_percentile_difference(df: pd.DataFrame) -> None:
    """
    Plots the average difference between AQI and emissions
    percentile rankings for each county across all years.
    """
    county_avg = (
        df.groupby("County")["Percentile Difference"]
        .mean()
        .sort_values()
    )

    county_avg.plot(kind="barh")

    plt.xlabel("Average Percentile Difference")
    plt.ylabel("County")
    plt.title("Average AQI and Emissions Ranking Disparity")
    plt.show()

def __main__():
    df = pd.read_csv(GHG_plus_AQI)

    #plot_yearly_emissions_and_aqi(df)
    df["Emissions Percentile"] = (
        df.groupby("Year")["Selected GHG Emissions (MTCO2e)"]
        .rank(pct=True) * 100
    )

    df["AQI Percentile"] = (
        df.groupby("Year")["Median AQI"]
        .rank(pct=True) * 100
    )

    df["Percentile Difference"] = (
        df["AQI Percentile"] - df["Emissions Percentile"]
    )
    plot_percentile_heatmap(df)
    plot_average_percentile_difference(df)

if __name__ == "__main__":
    __main__()