"""
This program creates visualizations comparing median AQI and GHG emissions
percentiles in counties in Washington State from the years 2012 to 2024 in
an attempt to answer the question: Compared to other counties in the same
year, which counties in Washington consistently have poorer air quality
compared to their GHG emissions?
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import textwrap

GHG_plus_AQI = "GHG_plus_AQI.csv"


def finding_percentile_difference(df: pd.DataFrame) -> pd.DataFrame:
    """
    This function calculates the emissions and AQI percentiles for each county
    and subtracts the emissions percentile from the AQI percentile. It returns
    a new dataframe with the percentile differences stored in a column.
    """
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
    return df


def plot_percentile_heatmap(df: pd.DataFrame) -> None:
    """
    This function takes in a dataframe containing information about a county's
    median AQI and GHG emissions percentiles and plots a heatmap of the
    percentile differences by county and year.
    """
    heatmap_data = df.pivot(index="County",
                            columns="Year",
                            values="Percentile Difference")
    sns.heatmap(heatmap_data,
                cmap="RdBu_r",
                center=0,
                vmin=-100,
                vmax=100)

    plt.title(
        "Median AQI and GHG Emissions Percentile Difference"
        " by County and Year"
    )

    caption = (
        "Figure 1. Heatmap of the difference between"
        " median AQI and GHG emissionspercentile rankings by county and year."
    )

    wrapped_caption = textwrap.fill(caption, width=70)

    plt.figtext(
        0.46, 0.03,
        wrapped_caption,
        ha="center",
        fontsize=10,
        style="italic"
    )

    plt.subplots_adjust(bottom=0.18)
    plt.show()


def high_AQI_compared_to_emissions(df: pd.DataFrame) -> None:
    """
    This function takes in a dataframe containing information about a county's
    median AQI and GHG emissions percentiles and creates a bar chart containing
    counties whose percentile difference exceeded a specific threshold and the
    number of times it exceeded the threshold.
    """
    threshold = 50

    mask = df["Percentile Difference"] > threshold
    filtered_data = df[mask]

    times_above_threshold = filtered_data.groupby("County")["Percentile Difference"].count()

    counties = list(times_above_threshold.index)
    num_times_above_threshold = list(times_above_threshold.values)
    times_above_threshold.sort_values().plot(kind="barh")
    plt.xlabel("Number of Years Percentile Difference Exceeded Threshold")
    plt.ylabel("County")
    plt.title("Counties with Years That Have High Median AQI"
              " and GHG Emissions Percentile Difference"
              )

    caption = (
        "Figure 2. Bar chart of the number of years each county's median AQI"
        " and GHG emissions percentile difference exceeded the"
        " threshold of 50."
    )

    wrapped_caption = textwrap.fill(caption, width=70)

    plt.figtext(
        0.50, 0.03,
        wrapped_caption,
        ha="center",
        fontsize=10,
        style="italic"
    )

    plt.subplots_adjust(bottom=0.18)
    plt.show()

    return counties, num_times_above_threshold


def yakima_AQI_compared_to_emissions(df: pd.DataFrame) -> None:
    """
    This function takes in a dataframe containing information about a county's
    median AQI and GHG emissions percentiles and creates two line charts
    showing Yakima's median AQI and GHG emissions percentiles over the years.
    """
    yakima_data = df[df["County"] == "Yakima"]
    fig, ax = plt.subplots(1, figsize=(15, 7))
    yakima_data.plot(x="Year", y="AQI Percentile", kind="line", ax=ax)
    yakima_data.plot(x="Year",
                     y="Emissions Percentile",
                     kind="line",
                     ax=ax)
    ax.set_xlabel("Year")
    ax.set_ylabel("Percentile")
    ax.set_title("Yakima County Median AQI and Emissions Percentiles"
                 " Over Time"
                 )
    caption = (
        "Figure 3. Line chart of Yakima County's median AQI and GHG emissions"
        " percentiles over the years."
    )

    wrapped_caption = textwrap.fill(caption, width=70)

    plt.figtext(
        0.50, 0.03,
        wrapped_caption,
        ha="center",
        fontsize=10,
        style="italic"
    )

    plt.subplots_adjust(bottom=0.18)
    plt.show()


def __main__():
    df = pd.read_csv(GHG_plus_AQI)
    df = finding_percentile_difference(df)
    df.to_csv("GHG_plus_AQI_percentiles.csv", index=False)

    plot_percentile_heatmap(df)
    high_AQI_compared_to_emissions(df)
    yakima_AQI_compared_to_emissions(df)


if __name__ == "__main__":
    __main__()
