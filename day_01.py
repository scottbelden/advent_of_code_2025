from utils import answer1, answer2, get_input

lines = get_input("day_01_input")

simple_rotations = 0
full_rotations = 0
current_position = 50

for line in lines:
    direction = line[0]
    steps = int(line[1:])

    if steps > 100:
        full_rotations += steps // 100
        steps %= 100

    if direction == "L":
        new_position = current_position - steps
    else:
        new_position = current_position + steps

    if new_position == 0 and current_position != 0:
        full_rotations += 1

    if new_position < 0:
        if current_position != 0:
            full_rotations += 1
        new_position %= 100

    if new_position >= 100:
        full_rotations += 1
        new_position %= 100

    if new_position == 0:
        simple_rotations += 1

    current_position = new_position


answer1(simple_rotations)

answer2(full_rotations)
