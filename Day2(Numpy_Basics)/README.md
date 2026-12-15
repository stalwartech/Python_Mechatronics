# Day 2: NumPy and accelerometer data

Day 2 introduces NumPy arrays and uses them to summarize and plot accelerometer
readings from `accelerometer.csv`. The virtual environment is stored in the
project root, one directory above this folder.

## Set up the environment

Open a terminal at the project root (the directory containing `Day2`), then
activate the project's virtual environment:

```bash
source .venv/bin/activate
```

Install the libraries used by the Day 2 files if they are not installed yet:

```bash
python -m pip install numpy matplotlib
```

## Run the lesson and exercise

Run these commands from the project root so the exercise can find
`accelerometer.csv`:

```bash
python Day2/lesson.py
python Day2/exercise.py
```

The lesson prints examples of array statistics, shape, indexing, vectorized
arithmetic, and reshaping. The exercise reads the CSV columns `x`, `y`, and `z`,
calculates mean, standard deviation, minimum, and maximum for each axis, then
opens a plot for each axis. Close each plot window to continue to the next one.

When you are finished, deactivate the virtual environment:

```bash
deactivate
```

## Topics covered

- Creating NumPy arrays
- Array shape, indexing, and reshaping
- Vectorized calculations
- Basic statistics with NumPy
- Loading named columns from a CSV file
- Plotting data with Matplotlib
