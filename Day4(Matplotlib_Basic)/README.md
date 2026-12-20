# Day 4: Matplotlib Basics

This lesson introduces Matplotlib by plotting motor sensor data from a CSV
file. The examples in `lessons.py` include line plots, plotting temperature
and vibration together, histograms, and scatter plots. The active example
displays a scatter plot of temperature against vibration; the other plot
examples are currently commented out.

## Requirements

The project virtual environment is in the project root, one directory above
this folder. From the project root, activate it:

```bash
source .venv/bin/activate
```

The lesson requires Pandas and Matplotlib. If they are not installed in the
active environment, install them with:

```bash
python -m pip install pandas matplotlib
```

## Input data

The lesson reads `Day4(Matplotlib_Basic)/motor_visualization.csv`. The CSV
contains the sensor columns used in the lesson, including `timestamp`,
`temperature`, and `vibration`.

## Run the lesson

Run this command from the project root:

```bash
python 'Day4(Matplotlib_Basic)/lessons.py'
```

The script loads and prints the CSV data, then displays a scatter plot with
temperature on the horizontal axis and vibration on the vertical axis. To try
the other plot examples, uncomment the relevant section in `lessons.py`.

## Exercise

`exercise.py` currently notes that its exercises have been completed in
`lessons.py`; it does not contain a separate runnable exercise yet.

## Topics covered

- Loading CSV sensor data with Pandas
- Creating line plots with `matplotlib.pyplot.plot`
- Comparing two measurements on shared or separate axes
- Displaying distributions with histograms
- Comparing two measurements with scatter plots
- Adding titles, axis labels, legends, and layout adjustments

When finished, leave the virtual environment with:

```bash
deactivate
```
