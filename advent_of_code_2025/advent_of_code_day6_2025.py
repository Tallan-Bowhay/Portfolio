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
def read_in_problems(filename):
    lines = []
    with open(filename) as file:
        while line := file.readline():
            line = line.strip().split()
            lines.append(line)

    return lines

raw_problems = read_in_problems("inputs/advent_day_6_part_1_input.txt")

raw_numbers = raw_problems[:-1]
operations = raw_problems[-1]
answers = [[] for _ in range(len(raw_numbers[0]))] #empty list to fill with answers

# %%
# Transpose numbers
numbers = [[raw_numbers[j][i] for j in range(len(raw_numbers))] for i in range(len(raw_numbers[0]))]

for col in range(len(numbers[0])):
    for row in range(len(numbers)):
        numbers[row][col] = int(numbers[row][col])


# %%
for problem in range(len(operations)):

    operation = operations[problem]

    if operation == "*":
        product = 1
        for number in numbers[problem]:
            product *= number
        answers[problem] = product

    elif operation == "+":
        answers[problem] = sum(numbers[problem])

    else:
        print("invalid operation")


print(sum(answers))
#print(answers)

# %%
def read_in_problems_for_ceph_math(filename):
    lines = []
    with open(filename) as file:
        while line := file.readline():
            line = line.strip("\n")
            lines.append(line)

    return lines

raw_ceph_problems = read_in_problems_for_ceph_math("inputs/advent_day_6_part_1_input.txt")
# print(raw_ceph_problems)

# %%
raw_ceph_numbers = raw_ceph_problems[:-1]

longest_len = max(len(number_string) for number_string in raw_ceph_numbers)
for number_string in range(len(raw_ceph_numbers)):
    raw_ceph_numbers[number_string] = raw_ceph_numbers[number_string].ljust(longest_len)

ceph_operations = raw_ceph_problems[-1].split()

# %%
ceph_answers = []

number_per_question = len(raw_ceph_numbers)

vertical_lines = ["".join(column).strip() for column in zip(*raw_ceph_numbers)]
#print(vertical_lines[0:10])

for operation in range(len(ceph_operations)):
    numbers = []
    for vertical_line in vertical_lines:
        if vertical_line.isdigit():
            numbers.append(int(vertical_line))
            #print(vertical_lines[1:3])
            vertical_lines = vertical_lines[1:]
        else:
            #print(vertical_lines[1:3])
            vertical_lines = vertical_lines[1:]
            break
    #print(numbers)

    if ceph_operations[operation] == "*":
        product = 1
        for number in numbers:
            product *= number
        ceph_answers.append(product)

    elif ceph_operations[operation] == "+":
        ceph_answers.append(sum(numbers))

    else:
        print("invalid operation")

# print(len(ceph_answers))
# print(len(ceph_operations))
sum(ceph_answers)
