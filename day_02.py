from utils import answer1, answer2, get_input_as_str

puzzle_input = get_input_as_str("day_02_input")


id_ranges = puzzle_input.split(",")

biggest = max(int(id_range.split("-")[1]) for id_range in id_ranges)
print(biggest)

part_1_invalid = {int(str(i) + str(i)) for i in range(97979)}
part_2_invalid = (
    {int(str(i) * 10) for i in range(10)}
    | {int(str(i) * 9) for i in range(100)}
    | {int(str(i) * 8) for i in range(100)}
    | {int(str(i) * 7) for i in range(1000)}
    | {int(str(i) * 6) for i in range(1000)}
    | {int(str(i) * 5) for i in range(10000)}
    | {int(str(i) * 4) for i in range(10000)}
    | {int(str(i) * 3) for i in range(100000)}
    | {int(str(i) * 2) for i in range(100000)}
)

part_1_total_invalid = 0
part_2_total_invalid = 0
for id_range in id_ranges:
    start, end = id_range.split("-")
    start = int(start)
    end = int(end)
    ids = {i for i in range(start, end + 1)}

    part_1_total_invalid += sum(ids & part_1_invalid)
    part_2_total_invalid += sum(ids & part_2_invalid)

answer1(part_1_total_invalid)

answer2(part_2_total_invalid)
