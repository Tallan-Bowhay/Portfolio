# Advent of Code 2025

My solutions to [Advent of Code 2025](https://adventofcode.com/2025), completed using Python.

[Advent of Code](https://adventofcode.com/) is an annual programming challenge consisting of a series of programming puzzles released throughout December. This folder contains my solutions to all 12 days of the 2025 event.

## Project Structure

```text
advent_of_code_2025/
│
├── inputs/
│   ├── advent_day_1_example.txt
│   ├── advent_day_2_example.txt
│   ├── ...
│   └── advent_day_12_example.txt
│
├── advent_of_code_day1_2025.ipynb
├── advent_of_code_day2_2025.ipynb
├── ...
└── advent_of_code_day12_2025.ipynb
```

Each day has its own Jupyter Notebook containing my solution. The notebooks are configured to run using the example inputs included in the `inputs` folder.

## My Approach

I primarily used Python's standard library when solving the problems. I generally tried to avoid adding external dependencies when they were not necessary, but used libraries when they provided a sensible solution to a particular problem.

For example, I used:

- **Polars** for several problems for dataframes and data manipulation.
- **A linear programming solver** for a problem where linear optimization was a natural approach.

The goal was to mostly use raw python but not to avoid libraries entirely, choosing to use appropriate tools when relevant.
## Results

I completed all 12 days of Advent of Code 2025 and earned all available stars.

The notebooks in this repository contain the solutions I developed, while the actual puzzle inputs I used are intentionally not included for reasons outlined below.

## Inputs and Advent of Code Content

Advent of Code asks users not to redistribute puzzle inputs, answers, or portions of the puzzle descriptions. More information can be found in the [Advent of Code FAQ](https://adventofcode.com/2025/about#faq_copying).

To respect these guidelines, this repository:

- Includes the example inputs provided by Advent of Code.
- Does not include my personal puzzle inputs.
- Does not reproduce the puzzle descriptions.
- Does not include the puzzle answers as standalone values.

The example inputs included in the repository follow this naming convention:

```text
advent_day_x_example.txt
```

When solving the puzzles, I saved my personal inputs locally using:

```text
advent_day_x_input.txt
```

These personal input files are not included in the repository.

Each notebook contains a commented-out input path that can be enabled to run the solution against the personal input instead of the example input.

## Running the Solutions

The notebooks are designed to run using the example inputs included in this repository.

To run a solution:

1. Clone the repository.
2. Open the `advent_of_code_2025` folder.
3. Open the notebook for the desired day.
4. Run the notebook using Jupyter Notebook, JupyterLab, or another environment that supports `.ipynb` files.

For example:

```text
advent_of_code_day12_2025.ipynb
```

will run using the corresponding example input in the `inputs` folder.

If you want to run a solution against a personal Advent of Code input, obtain the input directly from [Advent of Code](https://adventofcode.com/2025), save it locally using the expected filename, and uncomment the corresponding input line in the notebook.

## Why Advent of Code?

I first learned about Advent of Code when I applied for a job that required applicants to complete one of the Advent of Code challenges as part of the application process. I enjoyed solving the problem enough that I decided to continue working through the remaining challenges.

Advent of Code provided a useful way to practice programming, algorithms, data structures, and problem solving while working through a wide variety of challenges.
