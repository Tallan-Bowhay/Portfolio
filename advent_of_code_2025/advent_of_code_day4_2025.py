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
def get_paper_layout_from_file(filename):
    warehouse_layout = []

    rows = []
    with open(filename) as file:
        while line := file.readline():
            rows.append(str(line.rstrip()))

    for row in rows:
       spaces = list(row)
       warehouse_layout.append(spaces)

    return warehouse_layout

input_warehouse = get_paper_layout_from_file("inputs/advent_day_4_part_1_input.txt")
example_warehouse = get_paper_layout_from_file("inputs/advent_day_4_part_1_example.txt")


# %%
def find_accessible_rolls(warehouse):
    free_rolls = 0
    edge_rolls = 0

    offsets = [
        (-1,-1),(-1,0),(-1,1),
        (0,-1),        (0,1),
        (1,-1),(1,0), (1,1)
    ]

    for row in range(len(warehouse)):
        for col in range(len(warehouse[row])):

            neighbours = []
            for offset in offsets:
                row_coord = row + offset[0]
                col_coord = col + offset[1]
                if row_coord >= len(warehouse) or col_coord >= len(warehouse[row]) or row_coord < 0 or col_coord < 0:
                    neighbours.append("_")
                else:
                    neighbours.append(warehouse[row_coord][col_coord])
            #print(f"Row: {row}, Col: {col}, Neighbours: {neighbours}, Rolls: {neighbours.count('@')}")

            if neighbours.count("@") < 4 and warehouse[row][col] == "@":
                free_rolls += 1

    return free_rolls

find_accessible_rolls(input_warehouse)


# %%
def remove_accessible_rolls(warehouse):
    starting_warehouse = [row.copy() for row in warehouse]
    total_removed = 0

    offsets = [
        (-1,-1),(-1,0),(-1,1),
        (0,-1),        (0,1),
        (1,-1),(1,0), (1,1)
    ]

    for row in range(len(warehouse)):
        for col in range(len(warehouse[row])):

            neighbours = []
            for offset in offsets:
                row_coord = row + offset[0]
                col_coord = col + offset[1]
                if row_coord >= len(warehouse) or col_coord >= len(warehouse[row]) or row_coord < 0 or col_coord < 0:
                    neighbours.append("_")
                else:
                    neighbours.append(warehouse[row_coord][col_coord])
            #print(f"Row: {row}, Col: {col}, Neighbours: {neighbours}, Rolls: {neighbours.count('@')}")

            if neighbours.count("@") < 4 and warehouse[row][col] == "@":
                warehouse[row][col] = "."
                total_removed += 1


    if starting_warehouse == warehouse:
        return total_removed
    else:
        return total_removed + remove_accessible_rolls(warehouse)

remove_accessible_rolls(input_warehouse)
