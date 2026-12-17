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
# # Day 3 Part 1
# The following is my solution and approach to the following the coding problem found here: https://adventofcode.com/2025/day/3

# %% [markdown]
# loaded, preprocessed inputs

# %%
def get_battery_banks_from_file(filename):
    banks = []
    with open(filename) as file:
        while line := file.readline():
            banks.append(str(line.rstrip()))
    return banks

input_banks = get_battery_banks_from_file("inputs/advent_day_3_part_1_input.txt")
example_banks = [
    "987654321111111",
    "811111111111119",
    "234234234234278",
    "818181911112111"
]


# %% [markdown]
# Created Function

# %%
def find_largest_joltage(battery_bank):
    leading_digit = battery_bank[0]
    second_digit = battery_bank[1]
    for battery in range(1,len(battery_bank)):
        # print(f"Battery:{battery}   Battery Value:{battery_bank[battery]}")
        # print(f"leading digit: {leading_digit}")
        # print(f"second digit: {second_digit}")
        if (battery_bank[battery] > leading_digit) and (battery < len(battery_bank)-1):
            leading_digit = battery_bank[battery]
            second_digit = battery_bank[battery+1]
        elif battery_bank[battery] > second_digit:
            second_digit = battery_bank[battery]
        else:
            pass
    return leading_digit+second_digit

print(find_largest_joltage("987654321111111"))


# %% [markdown]
# Calculated Solution

# %%
def find_total_output_joltage(battery_banks):
    total_output = 0
    for bank in battery_banks:
        total_output += int(find_largest_joltage(bank))
    return total_output

find_total_output_joltage(input_banks)


# %% [markdown]
# # Day 3 Part 2

# %% [markdown]
# Used the following block to think out my approach and test as I went

# %%
# test = "987654321111111"
#
# left_bound = 0
# right_bound = len(test)-1
# joltage = ""
#
# for testing in range(1,13):
#     right_bound = len(test)-(12-testing)
#     print(right_bound)
#     available_range = test[left_bound:right_bound]
#     print(available_range)
#     max_digit = max(char for char in available_range if char.isdigit())
#     digit_index = available_range.index(max_digit)
#     left_bound = left_bound + digit_index + 1
#     #print(digit_index, max_digit)
#     joltage = joltage + max_digit
# print(joltage)

# %% [markdown]
# Reworked the above cell into a function

# %%
def find_largest_joltage_with_safety_override(battery_bank, active_batteries = 12):
    joltage = ""
    left_bound = 0
    for battery_digit in range(1,active_batteries+1):
        right_bound = len(battery_bank)-(active_batteries-battery_digit)
        available_range = battery_bank[left_bound:right_bound]

        max_digit = max(char for char in available_range if char.isdigit())
        digit_index = available_range.index(max_digit)

        left_bound = left_bound + digit_index + 1
        joltage = joltage + max_digit

    return joltage


# %% [markdown]
# Calculated final solution

# %%
def find_total_output_joltage_with_safety_override(battery_banks):
    total_output = 0
    for bank in battery_banks:
        total_output += int(find_largest_joltage_with_safety_override(bank))
    return total_output

print(find_total_output_joltage_with_safety_override(example_banks))
print(find_total_output_joltage_with_safety_override(input_banks)) # 171741365473332
