# CSE163
## Installations:
1) Pandas
2) Seaborn

## Data Processing:
### py files:
1) AQI_Data/CSV_file_processing.py
   - Combines all of the files in AQI_Data/Original_CSV_files
   - Filters the combined CSV for only the rows with counties that appear in every year
3) GHG_Data/CSV_file_procssing_GHG.py
   - Filters the GHG emissions data for only the rows with counties that appear in every year
5) GHG_and_AQI/Creating_GHG_Plus_AQI_CSV/filtering_ghg_and_aqi_for_q1.py
   - Filters the files GHG_and_AQI/Creating_GHG_Plus_AQI_CSV/GHG_Reporting_Program_Publication_processed.csv and GHG_and_AQI/Creating_GHG_Plus_AQI_CSV/annual_aqi_by_county_washington_all.csv for rows with counties that appear in both files
   - Filters the two files for columns that are relavant to research question 1
   - Merges the two files together
## Question 1:
### py files:
1) 
