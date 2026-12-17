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
import polars as pl
import math


# %%
def read_in_junction_boxes(filename):
    file_boxes = []
    with open(filename) as file:
        while line := file.readline():
            line = line.split()
            line = line[0].replace(",","_")
            file_boxes.append(line)
    return file_boxes

#input_junction_boxes = read_in_junction_boxes("inputs/advent_day_8_part_1_example.txt")
input_junction_boxes = read_in_junction_boxes("inputs/advent_day_8_part_1_input.txt")

boxes_df = pl.DataFrame({"junction_box":input_junction_boxes})
boxes_df = boxes_df.with_columns(
    pl.col("junction_box").str.split(by="_").list.get(0).cast(int).alias("x_cord"),
    pl.col("junction_box").str.split(by="_").list.get(1).cast(int).alias("y_cord"),
    pl.col("junction_box").str.split(by="_").list.get(2).cast(int).alias("z_cord"),
    circuit = pl.lit(None).cast(pl.Int8)
)
boxes_df


# %%
def calculate_distance_xyz(x1,y1,z1,x2,y2,z2):
    distance = math.sqrt( (x1-x2)**2 + (y1-y2)**2 + (z1-z2)**2 )
    return distance

calculate_distance_xyz(0,0,0,1,1,1)

# %%
rows = list(boxes_df.iter_rows())
box_distances = []
box_pairs_a_boxes = []
box_pairs_b_boxes = []
pairs_count = 0

for i, row in enumerate(rows):
    for comparison_row in rows[i+1:]:
        pairs_count += 1

        box_a = row[0]
        box_b = comparison_row[0]

        row_distance = (calculate_distance_xyz(row[1],row[2],row[3],comparison_row[1],comparison_row[2],comparison_row[3]))

        box_pairs_a_boxes.append(box_a)
        box_pairs_b_boxes.append(box_b)
        box_distances.append(row_distance)



print(pairs_count)
box_pairs_df = pl.DataFrame(
    {"box_a":box_pairs_a_boxes,
    "box_b":box_pairs_b_boxes,
    "distance":box_distances}
).sort("distance")

box_pairs_df


# %%
def connect_junction_boxes(junction_boxes_df, junctions_pairs_df, n_connections):
    # If this was for more than a coding challenge I would add some tests/asserts to make sure the df is structured as suspected and required

    junctions_pairs_df = junctions_pairs_df.sort("distance")
    box_a = junctions_pairs_df.item(0,"box_a")
    box_b = junctions_pairs_df.item(0,"box_b")

    # Init first circuit
    junction_boxes_df = junction_boxes_df.with_columns(
        circuit = pl.when(pl.col("junction_box") == box_a).then(1).otherwise(pl.col("circuit")),
    )
    print("Made first connection")

    pair_index = 1
    connections_made = 1
    next_free_circuit_number = 2

    while connections_made < n_connections:

        box_a = junctions_pairs_df.item(pair_index,"box_a")
        box_b = junctions_pairs_df.item(pair_index,"box_b")

        box_a_circuit = junction_boxes_df.filter(pl.col("junction_box") == box_a).select("circuit").item()
        box_b_circuit = junction_boxes_df.filter(pl.col("junction_box") == box_b).select("circuit").item()


        a_in_circuit = True if box_a_circuit is not None else False
        b_in_circuit = True if box_b_circuit is not None else False
        a_b_in_same_circuit = True if box_a_circuit == box_b_circuit else False

        if a_in_circuit and b_in_circuit:
            if a_b_in_same_circuit:
                #print("Did nothing, moved to next connection")
                connections_made += 1  ## TODO note that this and the pair index change are in every part of the if else tree, it could and arguably should just sit at the end of the loop to reduce code, but I found this way helped me think about it as I was debuging.
                pair_index += 1
            else:
                junction_boxes_df = junction_boxes_df.with_columns(
                    circuit = pl.when(pl.col("circuit") == box_b_circuit).then(box_a_circuit).otherwise(pl.col("circuit")),
                )
                #print("Combined circuits")
                connections_made += 1
                pair_index += 1
        elif a_in_circuit:
            junction_boxes_df = junction_boxes_df.with_columns(
                circuit = pl.when(pl.col("junction_box") == box_b).then(box_a_circuit).otherwise(pl.col("circuit")),
            )
            #print("Added box b to circuit")
            connections_made += 1
            pair_index += 1
        elif b_in_circuit:
            junction_boxes_df = junction_boxes_df.with_columns(
                circuit = pl.when(pl.col("junction_box") == box_a).then(box_b_circuit).otherwise(pl.col("circuit")),
            )
            #print("Added box a to circuit")
            connections_made += 1
            pair_index += 1
        else:
            junction_boxes_df = junction_boxes_df.with_columns(
                circuit = pl.when(pl.col("junction_box").is_in([box_a, box_b])).then(next_free_circuit_number).otherwise(pl.col("circuit")),
            )
            #print("Created new circuit with boxes a and b")
            connections_made += 1
            next_free_circuit_number += 1
            pair_index += 1

    junction_boxes_df = junction_boxes_df.with_columns(
        circuit = pl.when(pl.col("circuit").is_null())
        .then(
            next_free_circuit_number + pl.col("circuit").is_null().cum_sum() - 1
        )
        .otherwise(pl.col("circuit"))
    )

    return junction_boxes_df


connected_boxes_df = connect_junction_boxes(boxes_df, box_pairs_df, 1000)
connected_boxes_df.sort("circuit")

# %%
connected_boxes_df.group_by("circuit").len(name="size").sort("size")


# %%
def connect_all_junction_boxes(junction_boxes_df, junctions_pairs_df):
    # If this was for more than a coding challenge I would add some tests/asserts to make sure the df is structured as suspected and required

    junctions_pairs_df = junctions_pairs_df.sort("distance")
    box_a = junctions_pairs_df.item(0,"box_a")
    box_b = junctions_pairs_df.item(0,"box_b")

    # Init first circuit
    junction_boxes_df = junction_boxes_df.with_columns(
        circuit = pl.when(pl.col("junction_box") == box_a).then(1).otherwise(pl.col("circuit")),
    )
    print("Made first connection")

    last_updated_circuit = 1
    pair_index = 1
    connections_made = 1
    next_free_circuit_number = 2

    while len(junction_boxes_df) != len(junction_boxes_df.filter(pl.col("circuit")== last_updated_circuit)):

        box_a = junctions_pairs_df.item(pair_index,"box_a")
        box_b = junctions_pairs_df.item(pair_index,"box_b")

        box_a_circuit = junction_boxes_df.filter(pl.col("junction_box") == box_a).select("circuit").item()
        box_b_circuit = junction_boxes_df.filter(pl.col("junction_box") == box_b).select("circuit").item()


        a_in_circuit = True if box_a_circuit is not None else False
        b_in_circuit = True if box_b_circuit is not None else False
        a_b_in_same_circuit = True if box_a_circuit == box_b_circuit else False

        if a_in_circuit and b_in_circuit:
            if a_b_in_same_circuit:
                #print("Did nothing, moved to next connection")
                connections_made += 1  ## TODO note that this and the pair index change are in every part of the if else tree, it could and arguably should just sit at the end of the loop to reduce code, but I found this way helped me think about it as I was debuging.
                pair_index += 1
            else:
                junction_boxes_df = junction_boxes_df.with_columns(
                    circuit = pl.when(pl.col("circuit") == box_b_circuit).then(box_a_circuit).otherwise(pl.col("circuit")),
                )
                last_updated_circuit = box_a_circuit
                #print("Combined circuits")
                connections_made += 1
                pair_index += 1
        elif a_in_circuit:
            junction_boxes_df = junction_boxes_df.with_columns(
                circuit = pl.when(pl.col("junction_box") == box_b).then(box_a_circuit).otherwise(pl.col("circuit")),
            )
            #print("Added box b to circuit")
            last_updated_circuit = box_a_circuit
            connections_made += 1
            pair_index += 1
        elif b_in_circuit:
            junction_boxes_df = junction_boxes_df.with_columns(
                circuit = pl.when(pl.col("junction_box") == box_a).then(box_b_circuit).otherwise(pl.col("circuit")),
            )
            #print("Added box a to circuit")
            last_updated_circuit = box_b_circuit
            connections_made += 1
            pair_index += 1
        else:
            junction_boxes_df = junction_boxes_df.with_columns(
                circuit = pl.when(pl.col("junction_box").is_in([box_a, box_b])).then(next_free_circuit_number).otherwise(pl.col("circuit")),
            )
            #print("Created new circuit with boxes a and b")
            last_updated_circuit = next_free_circuit_number
            connections_made += 1
            next_free_circuit_number += 1
            pair_index += 1

    junction_boxes_df = junction_boxes_df.with_columns(
        circuit = pl.when(pl.col("circuit").is_null())
        .then(
            next_free_circuit_number + pl.col("circuit").is_null().cum_sum() - 1
        )
        .otherwise(pl.col("circuit"))
    )

    print(box_a,box_b)

    return junction_boxes_df


connected_boxes_df = connect_all_junction_boxes(boxes_df, box_pairs_df)
connected_boxes_df.sort("circuit")

# %%
