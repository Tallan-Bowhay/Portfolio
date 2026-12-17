# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.6
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
# ---

# %%
import random

def read_in_machines(filename):
    machines = {}
    with open(filename) as file:
        while line := file.readline():
            line = line.strip()
            line = line.split()

            activation = line[0]
            activation_sequence = []

            for value in activation[1:-1]:
                if value == "#":
                    activation_sequence.append(1)
                else:
                    activation_sequence.append(0)

            buttons = []

            for button in line[1:-1]:
                button = button.strip("()")
                button = button.split(",")
                button_sequence = [0] * len(activation_sequence)

                for value in button:
                    button_sequence[int(value)] = 1

                buttons.append(button_sequence)

            joltage = line[-1].strip("{}").split(",")
            joltage = [int(value) for value in line[-1].strip("{}").split(",")]

            machines[activation + str(random.randint(10000, 99999))] = {
                "activation_sequence": activation_sequence,
                "buttons": buttons,
                "joltage": joltage
            }

    return machines

input_machines = read_in_machines("inputs/advent_day_10_part_1_input.txt")
#input_machines = read_in_machines("inputs/advent_day_10_part_1_example.txt")
input_machines


# %%
def xor_buttons (button_a, button_b):
    result_sequence = []
    for button_a_position, button_b_position in zip(button_a, button_b):
        result_sequence.append(button_a_position ^ button_b_position)
    return result_sequence

example_sequence = [0, 1, 1, 0]
example_buttons = [[0, 0, 0, 1],[0, 1, 0, 1]]

xor_buttons(example_buttons[0],example_buttons[1])

# %%
import itertools

def find_machine_min_button_presses(required_sequence, buttons):
    required_sequence = tuple(required_sequence)

    if not any(required_sequence):
        return 0

    buttons = [tuple(button) for button in buttons]

    for min_presses in range(1, len(buttons) + 1):
        for button_combo in itertools.combinations(buttons, min_presses):
            result_sequence = button_combo[0]

            for button in button_combo[1:]:
                result_sequence = xor_buttons(result_sequence, button)

            if tuple(result_sequence) == required_sequence:
                return min_presses
    print("Failed to find a working sequence")
    return np.inf


find_machine_min_button_presses(example_sequence,example_buttons)


# %%
def find_total_presses(machines):
    machine_presses = []
    for machine in machines:
        machine_activation_sequence = machines[machine]["activation_sequence"]
        machine_buttons = machines[machine]["buttons"]
        machine_presses.append(find_machine_min_button_presses(machine_activation_sequence, machine_buttons))
    return sum(machine_presses)

find_total_presses(input_machines)

# %%
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds


def find_machine_min_button_presses_joltage(required_sequence, buttons):
    required_sequence = [int(value) for value in required_sequence]

    button_matrix = np.array(buttons).T
    required_sequence = np.array(required_sequence)

    objective = np.ones(len(buttons))

    constraint = LinearConstraint(
        button_matrix,
        required_sequence,
        required_sequence
    )

    bounds = Bounds(
        0,
        np.inf
    )

    result = milp(
        c=objective,
        integrality=np.ones(len(buttons)),
        bounds=bounds,
        constraints=constraint
    )

    return round(result.fun)



# %%
def find_total_presses_joltage(machines):
    machine_presses = []
    for machine in machines:
        machine_joltage = machines[machine]["joltage"]
        machine_buttons = machines[machine]["buttons"]
        machine_presses.append(find_machine_min_button_presses_joltage(machine_joltage,machine_buttons))
    return sum(machine_presses)

find_total_presses_joltage(input_machines)
