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
def read_in_ingredient_data(filename):
    lines = []
    ranges = []
    ingredients = []

    with open(filename) as file:
        while line := file.readline():
            lines.append(str(line.rstrip()))

    past_blank = False
    for line in lines:
        if line == '':
            past_blank = True
        elif past_blank:
            ingredients.append(line)
        else:
            ranges.append(line)



    return ranges, ingredients

input_ranges, input_ingredients = read_in_ingredient_data("inputs/advent_day_5_part_1_input.txt")
#input_ranges, input_ingredients = read_in_ingredient_data("inputs/advent_day_5_part_1_example.txt")

# %% [markdown]
# the below was my first thought/attempt, it is to slow/memory intensive for this so I had to change plans

# %%
# fresh_ids = []
# for id_range in input_ranges:
#     min_id, max_id = id_range.split("-")
#     for id_num in range(int(min_id), int(max_id) + 1):
#         fresh_ids.append(id_num)
#
# fresh_ids = list(set(fresh_ids))
# print(fresh_ids)
#
# for input_ingredient in input_ingredients:
#     if input_ingredient not in fresh_ids:
#         try:
#             input_ingredients.remove(input_ingredient)
#         except:
#             pass
#
# len(input_ingredients)

# %%
fresh_ids = []
for input_ingredient in input_ingredients:
    for input_range in input_ranges:
        min_id, max_id = input_range.split("-")
        if (int(input_ingredient) >= int(min_id)) and (int(input_ingredient) <= int(max_id)):
            # print(min_id, input_ingredient, max_id)
            fresh_ids.append(input_ingredient)

print(len(set(fresh_ids)))


# %%
def find_cardinal_range (starting_range,ranges):
    min_id, max_id = starting_range.split("-")
    min_id = int(min_id)
    max_id = int(max_id)
    for range in ranges:
        range_min, range_max = range.split("-")
        range_min = int(range_min)
        range_max = int(range_max)

        # case 1
        if min_id > range_min and max_id < range_max:
            #print("case 1")
            min_id = range_min
            max_id = range_max

        # case 2
        elif max_id < range_min or min_id > range_max:
            #print("case 2 (nothing happens)")
            pass

        # case 3
        elif min_id > range_min and min_id <= range_max:
            #print("case 3")
            min_id = range_min

        # case 4
        elif max_id >= range_min and max_id < range_max:
            #print("case 4")
            max_id = range_max

        #case 5 (change nothing)
        else:
            #print("case 5 (nothing happens)")
            pass

    return f"{min_id}-{max_id}"


# %%
def simplify_ranges(ranges):
    new_ranges = []
    for range in ranges:
        cardinal_range = find_cardinal_range(range,ranges)
        #print(f"{range} --> {cardinal_range}")
        new_ranges.append(cardinal_range)
    if new_ranges != ranges:
        #print(new_ranges)
        print("================ RUN AGAIN ================")
        new_ranges = simplify_ranges(new_ranges)
    return set(new_ranges)

simplified_ranges = simplify_ranges(input_ranges)

# %%
rolling_difference = 0
for range in simplified_ranges:
    min_id, max_id = range.split("-")
    min_id = int(min_id)
    max_id = int(max_id)
    rolling_difference += max_id-min_id+1
rolling_difference
