# Page View Time Series Visualizer

A Python project for visualizing time series data of freeCodeCamp forum page views using line charts, bar charts, and box plots with Pandas, Matplotlib, and Seaborn.

## Project Overview

This project analyzes time series data containing the number of page views each day on the freeCodeCamp.org forum from 2016-05-09 to 2019-12-03. The visualizations help understand patterns in visits and identify yearly and monthly growth trends.

## Features

- **Data Cleaning**: Filter out outliers (top and bottom 2.5% of page views)
- **Line Chart**: Daily page views over time
- **Bar Chart**: Average daily page views by month grouped by year
- **Box Plots**: Year-wise and month-wise distribution analysis

## Dataset

The dataset `fcc-forum-pageviews.csv` contains:
- `date`: The date of record (from 2016-05-09 to 2019-12-03)
- `value`: The number of page views on that date

## Installation

1. Clone or download this project
2. Ensure you have Python 3.7+ installed
3. Install the required packages:

```bash
pip install -r requirements.txt
 

Required Packages
pandas >= 1.3.0

seaborn >= 0.11.0

matplotlib >= 3.4.0

numpy >= 1.20.0

Usage
Place your fcc-forum-pageviews.csv file in the project directory

Run the main script:

bash
python main.py
This will:

Load and clean the time series data

Generate three visualizations:

Line plot of daily page views

Bar chart of average monthly page views by year

Box plots for year-wise and month-wise analysis

Run unit tests to verify functionality

Project Structure
text
page-view-time-series-visualizer/
├── time_series_visualizer.py  # Main implementation
├── main.py                    # Entry point for testing
├── test_module.py             # Unit tests
├── requirements.txt           # Dependencies
└── README.md                  # This file
Functions
draw_line_plot()
Creates a line chart showing daily page views from May 2016 to December 2019.

draw_bar_plot()
Creates a bar chart showing average daily page views for each month grouped by year.

draw_box_plot()
Creates two adjacent box plots:

Year-wise Box Plot (Trend): Shows distribution of page views by year

Month-wise Box Plot (Seasonality): Shows seasonal patterns in page views

Data Processing Steps
Data Import: Load CSV with date parsing and set date as index

Data Cleaning: Remove top and bottom 2.5% outliers

Visualization: Create three different types of plots for analysis

Testing
Run the unit tests to verify the implementation:

bash
python main.py
Or run tests directly:

bash
python -m unittest test_module.py
Output
The project generates three visualizations:

Line Plot: Shows the trend of daily page views over time

Bar Chart: Compares average monthly page views across years

Box Plots: Analyze distribution and seasonality patterns

License
This project is part of the freeCodeCamp Data Analysis with Python curriculum.

Acknowledgments
freeCodeCamp for the project specification and dataset

Pandas, Matplotlib, and Seaborn communities for the excellent visualization libraries

