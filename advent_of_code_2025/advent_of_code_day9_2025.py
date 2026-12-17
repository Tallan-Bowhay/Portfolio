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
def read_in_points(filename):
    points = []
    with open(filename) as file:
        while line := file.readline():
            line = line.strip().split(",")
            line = [int(cord) for cord in line]
            points.append(line)
    return points

points = read_in_points("inputs/advent_day_9_part_1_input.txt")


# %%
def get_rectangle_size_from_corners(x1, y1, x2, y2) -> int:
    length = abs(x2 - x1)+1
    width = abs(y2 - y1)+1
    return length * width


# %%
def brute_force_find_largest_area(points_list):
    max_area = 0
    for point in points_list:
        for comparison_point in points_list:
            #print(point, " - ", comparison_point)
            area = get_rectangle_size_from_corners(point[0], point[1], comparison_point[0], comparison_point[1])
            #print(area)
            if area > max_area:
                max_area = area
    return max_area

brute_force_find_largest_area(points)


# %%
def find_largest_green_tile_area(points_list):
    max_area = 0
    for point in points_list:
        for comparison_point in points_list:
            #print(point, " - ", comparison_point)
            area = get_rectangle_size_from_corners(point[0], point[1], comparison_point[0], comparison_point[1])
            #print(area)
            if area > max_area:
                max_area = area
    return max_area

brute_force_find_largest_area(points)

# %%
from shapely.geometry import Polygon

def create_rectangle_polygon(x1, y1, x2, y2):
    rectangle_polygon = Polygon([(x1, y1), (x1, y2), (x2, y2), (x2, y1)])
    return rectangle_polygon

def find_largest_green_tile_area(points_list):
    points_polygon = Polygon(points)

    max_area = 0
    for point in points_list:
        for comparison_point in points_list:
            x1 = point[0]
            y1 = point[1]
            x2 = comparison_point[0]
            y2 = comparison_point[1]

            rectangle = create_rectangle_polygon(x1, y1, x2, y2)

            #print(point, " - ", comparison_point)
            area = get_rectangle_size_from_corners(x1, y1, x2, y2)
            #print(area)
            if (area > max_area) and (points_polygon.covers(rectangle)):
                max_area = area
                point_a = comparison_point
                point_b = point
    print(point_a," to ", point_b)
    return max_area

find_largest_green_tile_area(points)

# %%

1473551379 < 3032487354

# %%
3032487354 is high

# %%
import plotly.express as px

xs = [points[x][0]/100 for x in range(len(points))]
ys = [points[y][1]/100 for y in range(len(points))]

fig = px.line(x=xs, y=ys)
fig

# %%

# %%
if 3 or more points exist on the same x or y then we only need to conider the end points
