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
def read_in_manifold(filename):
    file_manifold = []
    with open(filename) as file:
        while line := file.readline():
            line = line.strip()
            file_manifold.append(line)
    return file_manifold

manifold = read_in_manifold("inputs/advent_day_7_part_1_input.txt")
#manifold = read_in_manifold("inputs/advent_day_7_part_1_example")
manifold

# %%
level_number = 0
start_location = None
active_positions = []
split_count = 0


for level in manifold:
    level_split_count = 0
    if start_location is None:
        for char in range(len(level)):
            if level[char] == "S":
                start_location = "Found"
                active_positions = [char]
                print(f"Start found at level {level_number}, position {active_positions[0]}")
    else:
        last_level_active_positions = list(set(active_positions))
        active_positions = []
        for position in last_level_active_positions:
            if level[position] == ".":
                active_positions.append(position)
            elif level[position] == "^":
                level_split_count += 1
                left_position = position - 1
                right_position = position + 1
                if left_position >= 0:
                    active_positions.append(left_position)
                if right_position < len(level):
                    active_positions.append(right_position)

    #print(f"Level {level_number} has {active_positions} as active positions and split {level_split_count} times")
    level_number += 1
    split_count += level_split_count


split_count

# %%
level_number = 0
start_location = None
active_positions = []
timeline_map = [list(level) for level in manifold]

for level in manifold:
    if start_location is None:
        for char in range(len(level)):
            if level[char] == "S":
                start_location = "Found"
                active_positions = [char]
                #timelines = [char]

                print(timeline_map[level_number][char])
                timeline_map[level_number][char] = 1

                print(f"Start found at level {level_number}, position {active_positions[0]}")
    else:
        last_level_active_positions = list(set(active_positions))
        active_positions = []
        for position in last_level_active_positions:
            if level[position] == ".":
                active_positions.append(position)

                if isinstance(timeline_map[level_number][position],str):
                    timeline_map[level_number][position] = timeline_map[level_number-1][position]
                else:
                    timeline_map[level_number][position] = timeline_map[level_number][position] + timeline_map[level_number-1][position]

                #timelines.append(position)
            elif level[position] == "^":
                timelines = timelines + 2
                left_position = position - 1
                right_position = position + 1
                if left_position >= 0:
                    active_positions.append(left_position)

                    if isinstance(timeline_map[level_number][left_position],str):
                        timeline_map[level_number][left_position] = timeline_map[level_number-1][left_position+1]
                    else:
                        timeline_map[level_number][left_position] = timeline_map[level_number][left_position] + timeline_map[level_number-1][left_position+1]

                if right_position < len(level):
                    active_positions.append(right_position)

                    if isinstance(timeline_map[level_number][right_position],str):
                        timeline_map[level_number][right_position] = timeline_map[level_number-1][right_position-1]
                    else:
                        timeline_map[level_number][right_position] = timeline_map[level_number][right_position] + timeline_map[level_number-1][right_position-1]

    level_number += 1


timeline_map

# %%
timeline_key = timeline_map[-1]

total_timelines = 0
for terminus in timeline_key:
    if isinstance(terminus,int):
        total_timelines += terminus
total_timelines

sum(terminus for terminus in timeline_key if isinstance(terminus,int))
