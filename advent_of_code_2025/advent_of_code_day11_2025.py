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
def read_in_schema(filename):
    schema_dict = {}
    with open(filename) as file:
        while line := file.readline():
            line = line.strip()
            line = line.split(":")
            schema_dict[line[0]] = line[1].strip().split()
    return schema_dict


server_schema = read_in_schema("inputs/advent_day_11_part_1_example.txt")
server_schema = read_in_schema("inputs/advent_day_11_part_1_input.txt")


# %%
def find_ways_out(starting_node, exit_node, schema, first_call = True):
    if first_call:
        mem_schema = dict(schema)
        for key in mem_schema:
            mem_schema[key] = {
                "children_nodes" : schema[key],
                "visited" : False,
                "paths_to_exit_node": 0
            }
    else:
        mem_schema = schema

    total_paths_at_current_node = 0
    starting_node_children = mem_schema[starting_node]["children_nodes"]

    for node in starting_node_children:
        if node == exit_node:
            if exit_node != "out":
                mem_schema[node]["visited"] = True
                mem_schema[node]["paths_to_exit_node"] = 1
            total_paths_at_current_node = 1

        elif node == "out":
            pass

        elif mem_schema[node]["visited"]:
            total_paths_at_current_node += mem_schema[node]["paths_to_exit_node"]

        else:
            mem_schema[node]["paths_to_exit_node"] = find_ways_out(node, exit_node, mem_schema, first_call = False)
            mem_schema[node]["visited"] = True
            total_paths_at_current_node += mem_schema[node]["paths_to_exit_node"]


    return total_paths_at_current_node


find_ways_out("you", "out", server_schema)

# %%
print(find_ways_out("fft","dac", server_schema))
print(find_ways_out("dac","fft", server_schema))

# svr > fft > dac > out

# %%
leg_1 = find_ways_out("svr", "fft", server_schema)
print(f"leg 1: {leg_1}")
leg_2 = find_ways_out("fft", "dac", server_schema)
print(f"leg 2: {leg_2}")
leg_3 = find_ways_out("dac", "out", server_schema)
print(f"leg 3: {leg_3}")

print(f"Total: {leg_1 * leg_2 * leg_3}")


# %%
def find_ways_out(starting_node, exit_node, schema):
    #print(starting_node)
    paths = 0
    starting_node_children = schema[starting_node]

    for node in starting_node_children:
        if node == exit_node:
            paths += 1
        elif node == "out":
            pass
        else:
            ways_found = find_ways_out(node, exit_node, dict(schema))
            paths += ways_found



    return paths

find_ways_out("you", "out", dict(server_schema))

# %%
#print(find_ways_out("dac", "fft", server_schema))    # 0    >1sec

#print(find_ways_out("fft", "dac", server_schema))    #

# %%
#svr > fft > dac > out

detailed_server_schema = dict(server_schema)

for key, children_nodes in detailed_server_schema.items():
    detailed_server_schema[key] = {
        "children_nodes": children_nodes,
        "visited": False,
        "routes_fft": 0,
        "routes_dac": 0,
        "routes_out": 0

    }
detailed_server_schema ["you"]


# %%
def find_ways_out(starting_node, exit_node, schema):
    #print(starting_node)
    paths = 0
    starting_node_children = schema[starting_node]

    for node in starting_node_children:
        if node == exit_node:
            paths += 1
        elif node == "out":
            pass
        else:
            ways_found = find_ways_out(node, exit_node, dict(schema))
            paths += ways_found



    return paths

find_ways_out("you", "out", dict(server_schema))

# %%
leg_1_paths = find_leg_paths()
leg_2_paths = find_leg_paths()
leg_3_paths = find_leg_paths()

total_paths = leg_1_paths * leg_2_paths * leg_3_paths
print(total_paths)


# %%
def find_ways_out(starting_node, exit_node, schema):
    #print(starting_node)
    paths = 0
    starting_node_children = schema[starting_node]

    for node in starting_node_children:
        if node == exit_node:
            paths += 1
        else:
            ways_found = find_ways_out(node, exit_node, dict(schema))
            paths += ways_found



    return paths

find_ways_out("you", "out", dict(server_schema))


# %%
def find_bad_path(starting_node, exit_node, required_nodes, schema, found_nodes):
    if starting_node in required_nodes:
        found_nodes.add(starting_node)
    print(found_nodes)

    paths = 0
    starting_node_children = schema[starting_node]

    for node in starting_node_children:
        if node == exit_node:
            if required_nodes == found_nodes:
                paths += 1
        else:
            ways_found = find_bad_path(node, exit_node, required_nodes, schema, found_nodes)
            paths += ways_found



    return paths

find_bad_path("svr", "out", {"fft", "dac"}, server_schema, set())
