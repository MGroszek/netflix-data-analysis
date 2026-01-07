# Netflix Data Analysis (EDA)

## Project Overview
This project demonstrates a simple exploratory data analysis (EDA)
workflow using a real-world dataset. 

The main focus was a practice data inspection 
and creating basic visualizations that support analytical conclusions. 

## Technologies Used
- Python
- pandas
- matplotlib

## Analysis Steps
- Loaded and inspected the dataset structure
- Checked for missing values in each column
- Compared the number of Movies and TV Shows
- Identified the Top 10 producing countries
- Analyzed the trend of releases over time

## Key Insights
- Movies are more common than TV Shows on Netflix
- The United States is the leading content-producing country
- There is a strong increase in content releases after 2015
- Some columns (director, cast, country) contain many missing values

## Visualizations
The project generates the following charts:
- Movies vs TV Shows (bar chart)
- Top 10 producing countries (bar chart)
- Number of releases over time (line chart)

## How to Run the Project
1. Clone the repository
2. Install required libraries:
   ```bash
   pip install pandas matplotlib
3.Run the analysis script:
	python analysis.py

Notes

The original dataset file (netflix_titles.csv) is not included in the repository.
It can be downloaded from Kaggle:
Netflix Movies and TV Shows dataset.
