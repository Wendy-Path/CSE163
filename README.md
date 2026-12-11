# CSE163
## Installations
1) Pandas
2) Seaborn
### Instructions
1) Create an environment call CSE163
2) Install the libraries above
3) Activate the environment before running the files in the terminal
   
## Data Processing
### py files:
1) AQI_Data/CSV_file_processing.py
   - Combines all of the files in AQI_Data/Original_CSV_files
   - Filters the combined CSV for only the rows with counties that appear in every year
3) GHG_Data/CSV_file_processing_GHG.py
   - Filters the GHG emissions data for only the rows with counties that appear in every year
5) GHG_and_AQI/Creating_GHG_Plus_AQI_CSV/filtering_ghg_and_aqi_for_q1.py
   - Filters the files GHG_and_AQI/Creating_GHG_Plus_AQI_CSV/GHG_Reporting_Program_Publication_processed.csv and GHG_and_AQI/Creating_GHG_Plus_AQI_CSV/annual_aqi_by_county_washington_all.csv for rows with counties that appear in both files
   - Filters the two files for columns that are relavant to research question 1
   - Merges the two files together

## Question 1
### py files:
1) GHG_and_AQI/EDA/EDA.py
   - Preforms EDA on the file GHG_and_AQI/EDA/GHG_plus_AQI.csv
3) GHG_and_AQI/EDA/Testing_EDA.py

4) GHG_and_AQI/Question Investigation/GHG_plus_AQI_analysis.py
5) GHG_and_AQI/Question Investigation/analysis_testing.py
   
The processed files used by each python files are stored in the same folder.
### Reproducing Results:
