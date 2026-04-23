## Weather analysis app
weather analysis app it takes the data from generat_dataset.py and gives the plot.

## What it does
-generate_dataset.py is used to generate a csv file of weather data for 365 days called weather.csv.
-analysis.py takes the data from weather.csv.
-plots graph for Weather (temperature vs Number of days).
-histogram of temperature.
-bargraph of types of cloud

## How to run it
```bash 
-python generate_dataset.py 
-python analysis.py
```

## What you see
![Temperature over 365 days](charts/line_chart.png)
![Histogram of temperature distribution](charts/histogram.png)
![Cloud type count](charts/bar_chart.png)

## Libraries used
-Numpy 
-Pandas 
-Matplotlib