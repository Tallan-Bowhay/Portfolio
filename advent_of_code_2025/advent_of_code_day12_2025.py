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

# %%
regions_df = pl.read_csv("inputs/advent_day_12_part_1_input_b.txt", separator=" ", truncate_ragged_lines=True)
regions_df.head()

# %% [markdown]
#  as assuming no symmetry in any of the shapes there are 4 possible rotations and 4 flipped possible rotations

# %%
regions_df =  regions_df.with_columns(
    (pl.col("grid_size").str.slice(0,2)).cast(pl.Int32).alias("grid_width"),
    (pl.col("grid_size").str.slice(3,4)).cast(pl.Int32).alias("grid_length"),
)

regions_df =  regions_df.with_columns(
    (pl.col("grid_length") * pl.col("grid_width")).alias("grid_area"),
    ((pl.col("grid_length")-2) * (pl.col("grid_width")-2)).alias("placeable_positions")
)

regions_df= regions_df.with_columns(
    (pl.col("shape_0")+
    pl.col("shape_1")+
    pl.col("shape_2")+
    pl.col("shape_3")+
    pl.col("shape_4")+
    pl.col("shape_5")
).alias("total_shapes"))

regions_df = regions_df.with_columns((
    pl.col("total_shapes") * 8 # 8 is worst case
    * pl.col("placeable_positions")
).alias("total_possible_layouts"))

regions_df = regions_df.sort("total_possible_layouts", descending=True)

regions_df

# %%
# 0 has 7, 1 has 5, 2 has 6, 3 has 7, 4 has 7, and 5 as 7
regions_df = regions_df.with_columns((
 (pl.col("shape_0") * 7) +
 (pl.col("shape_1") * 5) +
 (pl.col("shape_2") * 6) +
 (pl.col("shape_3") * 7) +
 (pl.col("shape_4") * 7) +
 (pl.col("shape_5") * 7)
).alias("total_shape_area"))

regions_df = regions_df.with_columns((
    pl.col("total_shape_area") > pl.col("grid_area")
).alias("total_shape_area_greater_than_grid_area"))

regions_df

# %%
# This is currently incorrect as it is not considering grid dims
regions_df = regions_df.with_columns(
    (pl.col("grid_length")//3 * pl.col("grid_width")//3)
    .alias("naive_placements")
)

regions_df = regions_df.with_columns(
    (pl.col("naive_placements") >= pl.col("total_shapes")).alias("trivially_fits")
)

regions_df

# %%
regions_df.filter(
    (pl.col("total_shape_area_greater_than_grid_area")==False) &
    (pl.col("trivially_fits")==False)
)

# %%
regions_df.filter(
    (pl.col("trivially_fits")==True)
)
