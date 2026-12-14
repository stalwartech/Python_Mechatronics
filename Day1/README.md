# Day 1: Python setup and basics

This folder contains the Day 1 Python lesson and exercise. The project uses a
Python virtual environment in the project root (`../.venv`) so its Python
packages stay separate from the system Python installation.

## 1. Install Python

On Ubuntu or Debian, install Python and the tools needed to create virtual
environments:

```bash
sudo apt update
sudo apt install python3 python3-venv
```

Check that Python is available:

```bash
python3 --version
```

This project environment was created with Python 3.12.3. The exact version
available from your operating system may differ.

## 2. Create the project virtual environment

Open a terminal at the project root (the directory containing `Day1`), then
run:

```bash
python3 -m venv .venv
```

You only need to create the environment once. If `.venv` already exists, you
can skip this step.

## 3. Activate the environment

From the project root, run:

```bash
source .venv/bin/activate
```

`source` runs the activation script in the current shell. Activation adjusts
your `PATH` so commands such as `python` use the project's virtual environment.
Your terminal prompt will usually show `(.venv)` while it is active.

Confirm which Python is being used:

```bash
which python
python --version
```

The path from `which python` should end in `.venv/bin/python`. When you are
finished, leave the environment with:

```bash
deactivate
```

## 4. Run the Day 1 files

Keep the terminal at the project root, activate `.venv`, and run:

```bash
python Day1/lesson.py
python Day1/exercise.py
```

The exercise reads the CSV file stored in the project root, so running it from
the project root ensures the file path resolves correctly.

## Optional: activate automatically with `direnv`

The project root contains an `.envrc` that adds `.venv/bin` to `PATH` when
`direnv` loads the directory. If you have `direnv` installed and hooked into
your shell, run this once from the project root:

```bash
direnv allow
```

After that, entering the project directory loads the environment, and leaving
it unloads it. You can still use the manual `source .venv/bin/activate`
command when you prefer.

## Day 1 topics

- Variables and basic data types
- Functions and calculating an average
- Conditional statements
- Loops
- Reading CSV data with Python's built-in `csv` module
- Calculating minimum, maximum, and average values
