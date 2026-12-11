"""
This file tests the functions in GHG_plus_AQI_analysis.py
"""
import pandas as pd
import GHG_plus_AQI_analysis
TESTING_FILE = "GHG_plus_AQI_testing.csv"


def test_finding_percentile_difference(df: pd.DataFrame) -> None:
    """
    Tests finding_percentile_difference function.
    """
    df = GHG_plus_AQI_analysis.finding_percentile_difference(df)

    ghg_percentiles = [20, 40, 80, 100, 60, 20, 60, 80, 100, 40]
    aqi_percentiles = [100, 80, 40, 20, 60, 80, 60, 40, 20, 100]
    percentile_differences = [80, 40, -40, -80, 0, 60, 0, -40, -80, 60]

    assert ghg_percentiles == list(df["Emissions Percentile"])
    assert aqi_percentiles == list(df["AQI Percentile"])
    assert percentile_differences == list(df["Percentile Difference"])


def test_high_aqi_compared_to_emissions(df: pd.DataFrame) -> None:
    """
    Tests high_AQI_compared_to_emissions function.
    """
    info = GHG_plus_AQI_analysis.high_AQI_compared_to_emissions(df)
    counties, num_times_above_threshold = info
    assert counties == ["County A", "County E"]
    assert num_times_above_threshold == [2, 1]


def main():
    df = pd.read_csv(TESTING_FILE)
    test_finding_percentile_difference(df)
    test_high_aqi_compared_to_emissions(df)

    print("All tests passed.")


if __name__ == "__main__":
    main()
