# Day 3: Pandas Basics

This day introduces Pandas for loading, exploring, cleaning, filtering, and
summarizing tabular sensor data. The examples work with temperature, motor
operating-state, and vibration measurements stored in CSV files.

## Requirements

The project uses a virtual environment in the project root (the directory
containing `Day3(Pandas_Basics)`). From that directory, activate it:

```bash
source .venv/bin/activate
```

Pandas is required. If it is not installed in the active environment, install
it with:

```bash
python -m pip install pandas
```

## Input files

The scripts expect to be run from the project root, where these CSV files are
located:

- `dummyTemp.csv` for `lessons.py`
- `machine_log.csv` for `exercise.py`
- `machineTest.csv` for `practice.py`

## Lessons

Run the lesson from the project root:

```bash
python 'Day3(Pandas_Basics)/lessons.py'
```

It demonstrates reading a CSV into a DataFrame, filtering rows by temperature,
and calculating hourly temperature averages. For the hourly resampling to
work, the timestamp column must be parsed as dates and used as the index.
Update the `read_csv` line in `lessons.py` to:

```python
df = pd.read_csv(
    "./dummyTemp.csv",
    parse_dates=["timestamp"],
    index_col="timestamp",
)
```

## Exercise

Run the data-cleaning exercise from the project root:

```bash
python 'Day3(Pandas_Basics)/exercise.py'
```

The exercise converts Fahrenheit readings to Celsius, checks for unsupported
units, counts missing temperatures and duplicate timestamps, combines records
with duplicate timestamps, sorts and interpolates the time series, and saves
the cleaned data as `cleaned_machine_log.csv` in the project root. It also
prints a data-quality report and temperature summaries.

## Practice

Run the practice script from the project root:

```bash
python 'Day3(Pandas_Basics)/practice.py'
```

The practice script explores `machineTest.csv`, inspects missing values,
converts timestamps, and sorts records by operating state. It calculates the
overall average temperature, temperature mean and standard deviation by
condition, and maximum temperature by state. It also filters records by
vibration and temperature thresholds.

## Topics covered

- Reading CSV files into Pandas DataFrames
- Inspecting rows, columns, data types, and missing values
- Selecting and filtering rows
- Parsing and sorting timestamps
- Filling missing values and checking duplicate timestamps
- Converting temperature units and cleaning time-series data
- Grouping data and calculating mean, standard deviation, and maximum values
- Resampling time-series data by hour
- Saving cleaned data back to a CSV file

When finished, leave the virtual environment with:

```bash
deactivate
```
