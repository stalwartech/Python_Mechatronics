# Day 3: Pandas basics

This lesson uses Pandas to read and inspect CSV data, filter rows, group
measurements, resample time series, and clean machine temperature records. The
project's virtual environment is in the project root, one directory above this
folder.

## Set up the environment

From the project root (the directory containing `Day3(Pandas_Basics)`), activate
the virtual environment and install Pandas if needed:

```bash
source .venv/bin/activate
python -m pip install pandas
```

## Run the lesson

Run from the project root, because the lesson reads `dummyTemp.csv` from there:

```bash
python 'Day3(Pandas_Basics)/lessons.py'
```

The lesson demonstrates reading a CSV into a DataFrame, filtering rows by
temperature, and resampling measurements by hour. For resampling to work, the
timestamp column must be parsed and used as the DataFrame index. Update the
`read_csv` line in `lessons.py` to:

```python
df = pd.read_csv("./dummyTemp.csv", parse_dates=["timestamp"], index_col="timestamp")
```

## Run the exercise

The exercise reads `data/machine_log.csv` and writes the cleaned output to
`data/cleaned_machine_log.csv`. The supplied `machine_log.csv` is currently in
the project root, so create the expected folder and copy the input file before
running the exercise:

```bash
mkdir -p data
cp machine_log.csv data/machine_log.csv
python 'Day3(Pandas_Basics)/exercise.py'
```

The exercise converts Fahrenheit readings to Celsius, checks for unsupported
units, counts missing temperatures and duplicate timestamps, combines records
with duplicate timestamps, sorts and interpolates the time series, then saves
the cleaned data and prints a short quality report.

When finished, leave the virtual environment with:

```bash
deactivate
```

## Topics covered

- Reading CSV files into Pandas DataFrames
- Inspecting columns, missing values, and summary statistics
- Filtering rows and selecting columns
- Grouping and resampling time series
- Parsing timestamps
- Checking and cleaning data quality issues
- Converting temperature units and interpolating missing values
