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

# %% [markdown]
# # Day 1 Part 1
# The following is my solution and approach to the following the coding problem found here: https://adventofcode.com/2025/day/1

# %% [markdown]
# ## Inputs and Test Value

# %% [markdown]
# This block gets the input sequences from the text files

# %%
def get_lock_sequence_from_file(filename):
    sequence = []
    with open(filename) as file:
        while line := file.readline():
            sequence.append(str(line.rstrip()))
    return sequence

example_sequence = get_lock_sequence_from_file("inputs/advent_day_1_part_1_example.txt")
input_sequence = get_lock_sequence_from_file(
    "inputs/advent_day_1_part_1_input.txt")

print(example_sequence)


# %% [markdown]
# Then I made a function to get the password using modulo

# %%
def find_password(given_sequence):
    lock_starting_position = 50
    lock_position = lock_starting_position
    password = 0

    for step in given_sequence:
        direction = step[0]
        rotation_distance = int(step[1:])
        if direction == "R":
            lock_position = (lock_position + rotation_distance) % 100
        elif direction == "L":
            lock_position = (lock_position - rotation_distance) % 100
            # # I had a typo in the above line that was causing issues. I got a bit tunnel visioned and made the bellow code to get the correct output before I saw my issue.
            # overflow = rotation_distance - lock_position
            # if overflow > 0:
            #     lock_position = 100 - overflow
            # else:
            #     lock_position -= rotation_distance
        else:
            print("Invalid direction in sequence")
            break
        if lock_position == 0:
            password += 1
        # print(lock_position) # Used to check against example
    return password


# %% [markdown]
# Small block using the function to get the password

# %%
example_password = find_password(example_sequence)
print(example_password)

input_password = find_password(input_sequence)
print(input_password)


# %% [markdown]
# # Day 1 Part 2

# %% [markdown]
# Tweaked the function to get the password

# %%
def find_password_2(given_sequence):
    lock_starting_position = 50 # could make this an argument, it was not needed for this.
    lock_position = lock_starting_position
    password = 0

    for step in given_sequence:
        direction = step[0]
        rotation_distance = int(step[1:])

        while rotation_distance >= 100:
            rotation_distance -= 100
            password += 1

        if direction == "R":
            lock_position = (lock_position + rotation_distance)
            if lock_position >= 100:
                password += 1
            lock_position = lock_position % 100
        elif direction == "L":
            was_zero = True if lock_position == 0 else False
            lock_position = (lock_position - rotation_distance)
            if (lock_position <= 0) and (not was_zero):
                password += 1
            lock_position = lock_position % 100
        else:
            print("Invalid direction in sequence")
            break
    return password


# %% [markdown]
# Final cell to get password

# %%
example_sequence_modded = example_sequence.copy()
example_sequence_modded.append("R1000")
example_sequence_modded.append("L1000")
print(example_sequence_modded)

example_password_2 = find_password_2(example_sequence_modded)
print(example_password_2)

input_password_2 = find_password_2(input_sequence)
print(input_password_2)
