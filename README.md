# CSE163
## Installations
1) Pandas
2) Seaborn
3) json
4) pathlib
5) plotly.express
6) plotly.graph_objects
7) pandas
### Instructions
1) Create an environment called CSE163
2) Install the libraries above
3) Download the repository
4) Activate the environment before running the files in the repository
   
## Data Processing
### py files:
1) AQI_Data/CSV_file_processing.py
   - Combines all of the files in AQI_Data/Original_CSV_files
   - Filters the combined CSV for only the rows with counties that appear in every year
     
2) GHG_Data/CSV_file_processing_GHG.py
   - Filters the GHG emissions data for only the rows with counties that appear in every year
     
3) GHG_and_AQI/Creating_GHG_Plus_AQI_CSV/filtering_ghg_and_aqi_for_q1.py
   - Filters the files GHG_and_AQI/Creating_GHG_Plus_AQI_CSV/GHG_Reporting_Program_Publication_processed.csv and GHG_and_AQI/Creating_GHG_Plus_AQI_CSV/annual_aqi_by_county_washington_all.csv for rows with counties that appear in both files
   - Filters the two files for columns that are relavant to research question 1
   - Merges the two files together

## Question 1
### py files:
1) GHG_and_AQI/EDA/EDA.py
   - Preforms EDA on the file GHG_and_AQI/EDA/GHG_plus_AQI.csv
     
2) GHG_and_AQI/EDA/Testing_EDA.py
   - Test all calculations in GHG_and_AQI/EDA/GHG_plus_AQI.csv are acurate
     
4) GHG_and_AQI/Question Investigation/GHG_plus_AQI_analysis.py
   - Creates new columns in GHG_and_AQI/EDA/GHG_plus_AQI.csv that are needed for analyzing question 1
   - Creates graphs needed to analyze question 1
     
5) GHG_and_AQI/Question Investigation/analysis_testing.py
   - Tests implementation of GHG_and_AQI/Question Investigation/GHG_plus_AQI_analysis.py
   
### Reproducing Results:
The processed files used by each python files are stored in the same folder so there is no need to create them.
Run the files in the order above to recreate the results in our project. 

## Question 2 and 3
### py files:
1) map_graph.py
   - produces the animated graph over time for temperature and GHG emmisions from the new_temp.csv
2) map_graph_prec.py
   - produces an animated graph for precipitation and GHG emmisions from the new_prec.csv
3) EDA_computation.py
   - Does the EDA on the temperature dataset
4) testing_eda.py
   - Tests the eda computation  
5) testing_csv_processing.py
   - Tests the csv_processing on the temperature dataset
### py files for processing (dont need to run again pls)
1) CSV_processing.py
   - compiles all locations in WA together
2) json_processing.py
   - filters geodata for washington counties
3) filter_rows.py
   - filters data to remove rows that do not have data and only keeps data that will be used

### Reproducing Results
All files are processed and saved in the folder, so, you do not need to run the files that do processing
(processing files are used for both tempurature and precipitation so some things are commented to toggle between them)
Run map_graph.py and map_graph_prec.py to get the animated graphs