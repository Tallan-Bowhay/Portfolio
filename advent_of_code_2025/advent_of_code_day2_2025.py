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
# # Day 2 Part 1
# The following is my solution and approach to the following the coding problem found here: https://adventofcode.com/2025/day/2

# %% [markdown]
# ### Inputs and Test Value
# The following cell has our input ranges and the example ranges as strings and the known answer for the example

# %%
example_ranges_invalid_sum = 1227775554

input_ranges_str = "5542145-5582046,243-401,884211-917063,1174-1665,767028-791710,308275-370459,285243789-285316649,3303028-3361832,793080-871112,82187-123398,7788-14096,21-34,33187450-33443224,2750031-2956556,19974-42168,37655953-37738891,1759-2640,55544-75026,9938140738-9938223673,965895186-966026269,502675-625082,11041548-11204207,1-20,3679-7591,8642243-8776142,40-88,2872703083-2872760877,532-998,211488-230593,3088932-3236371,442734-459620,8484829519-8484873271,5859767462-5859911897,9987328-10008767,656641-673714,262248430-262271846"

example_ranges_str = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"

# %% [markdown]
# ## Solving Part 1
# First I made some cells to solve the question step by step

# %% [markdown]
# ### Convert the strings in to a list of Ids

# %%
example_ranges = example_ranges_str.split(",")

ids = []
for id_range in example_ranges:
    range_bounds = id_range.split("-")
    range_min = int(range_bounds[0])
    range_max = int(range_bounds[1])
    for id in range(range_min, range_max+1):
        ids.append(str(id))
print(f"First 5 ids:{ids[0:5]} \nLast 5 ids:{ids[-5:]}")

# %% [markdown]
# ### Determine if Id is valid

# %%
invalid_ids = []
valid_ids = []
for id in ids:
    # This was my first thought but is not needed as the bellow already handles these cases
    # if len(id) % 2 != 0:
    #     valid_ids.append(id)

    id_start, id_end = id[:(len(id)//2)], id[(len(id)//2):]
    if id_start == id_end:
        invalid_ids.append(id)
    else:
        valid_ids.append(id)
print(invalid_ids[0:5])
print(valid_ids[0:5])

# %% [markdown]
# ### Calculate sum of invalid Ids

# %%
invalid_ids_sum = sum(int(id) for id in invalid_ids)
invalid_ids_sum


# %% [markdown]
# ### Create function
# Then I used the above cells to make a single function to find ids from string
#

# %% [markdown]
# Normally I would remove the above cells used to solve the question step by step, as they are more for helping think thought the workflow and test code step by step. I have left them here to show a bit of my thought process. Removing these cells would help keep the notebook more streamlined and would help clean up the name space.

# %%
def find_invalid_ids(id_ranges_str:str) -> list:

    # First get ids from range string
    id_ranges = id_ranges_str.split(",")
    ids = []
    for id_range in id_ranges:
        range_bounds = id_range.split("-")
        range_min = int(range_bounds[0])
        range_max = int(range_bounds[1])
        for id in range(range_min, range_max+1):
            ids.append(str(id))

    # Then
    invalid_ids = []
    valid_ids = [] # not required for function but could be helpful for testing
    for id in ids:
        id_start, id_end = id[:(len(id)//2)], id[(len(id)//2):]
        if id_start == id_end:
            invalid_ids.append(id)
        else:
            valid_ids.append(id)
    return invalid_ids


# %% [markdown]
# ### Final Calculations
# Now we can use that function to find the bad ids, after that all that is left to do is calculate the sum. I checked the outputs by eye cell by cell but there is also a final test using an assert to make sure the function is doing as is expected

# %%
example_invalid_ids = find_invalid_ids(example_ranges_str)
example_invalid_ids_test_sum = sum(int(id) for id in example_invalid_ids)
assert example_invalid_ids_test_sum == example_ranges_invalid_sum, f"Function summed to {example_invalid_ids_test_sum}, not {example_ranges_invalid_sum} the expected values"

input_invalid_ids = find_invalid_ids(input_ranges_str)
input_invalid_ids_sum = sum(int(id) for id in input_invalid_ids)
print(input_invalid_ids_sum)


# %% [markdown]
# # Day 2 Part 2
# The second part uses a new criterion for bad ids, so we will need a new function that follows the new criterion

# %% [markdown]
# ## Solving Part 2

# %% [markdown]
# ### Helper functions
# This criteria is a little more involved, so I created the following helper functions.

# %%
def get_factors_sans_self(number):
    factors = []
    for i in range(1,number+1):
        if number % i == 0 and number != i:
            factors.append(i)
    return factors
print(get_factors_sans_self(12))

def segment_id(id, length):
    id_chunks = []
    for i in range(0, len(id), length):
        chunk = id[i:i + length]
        id_chunks.append(chunk)
    return id_chunks
print(segment_id("111111111111",1))
print(segment_id("111111111111",6))


# %% [markdown]
# ### Create New Function
# Then I used the helper functions to make a modified version of the old function that follows the new logic.

# %%
def find_invalid_ids_2(id_ranges_str:str) -> list:

    # First get ids from range string
    id_ranges = id_ranges_str.split(",")
    ids = []
    for id_range in id_ranges:
        range_bounds = id_range.split("-")
        range_min = int(range_bounds[0])
        range_max = int(range_bounds[1])
        for id in range(range_min, range_max+1):
            ids.append(str(id))

    invalid_ids = []

    for id in ids:
        possible_repetitive_id_segment_lengths = get_factors_sans_self(len(id))
        for length in possible_repetitive_id_segment_lengths:
            id_chunks = segment_id(id, length)
            if all(chunk == id_chunks[0] for chunk in id_chunks):
                invalid_ids.append(id)
                break
    return invalid_ids


# %% [markdown]
# ### Final Calculations Part 2
# Then as before we can use the function to find the bad ids and calculate the sum.

# %%
example_ranges_invalid_sum_2 = 4174379265

example_invalid_ids_2 = find_invalid_ids_2(example_ranges_str)
example_invalid_ids_test_sum_2 = sum(int(id) for id in example_invalid_ids_2)
assert example_invalid_ids_test_sum_2 == example_ranges_invalid_sum_2, f"Function summed to {example_invalid_ids_test_sum_2}, not {example_ranges_invalid_sum_2} the expected values"

input_invalid_ids_2 = find_invalid_ids_2(input_ranges_str)
input_invalid_ids_sum_2 = sum(int(id) for id in input_invalid_ids_2)
print(input_invalid_ids_sum_2)
