from utils import answer1, answer2, get_input

puzzle_input = get_input("day_03_input")

total_joltage = 0
for bank in puzzle_input:
    first_digit = max(bank[:-1])
    first_digit_index = bank.index(first_digit)
    second_digit = max(bank[first_digit_index + 1 :])

    total_joltage += int(first_digit + second_digit)

answer1(total_joltage)

# answer2()
