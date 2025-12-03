def parser(input_file: str):
    with open(input_file, "r") as f:
        for line in f.readlines():
            yield line.split("\n")[0]


def solve(input_file: str):
    max_joltage = 0

    for bank in parser(input_file):
        first_digit = 0
        first_digit_idx = 0
        last_digit = 0
        # Take the biggest number of all the bank string except last one
        for idx, joltage in enumerate(bank[:-1]):
            if int(joltage) > first_digit:
                first_digit = int(joltage)
                first_digit_idx = idx

        # Then biggest of rest of the chain
        last_digit = max([int(joltage) for joltage in bank[first_digit_idx + 1:]])

        max_joltage += 10 * first_digit + last_digit
    return max_joltage


def find_biggest_digit(bank: str, digits: int, start: int):
    digit = 0
    digit_idx = 0
    for idx, joltage in enumerate(bank[start:-(digits - 1)]):
        if int(joltage) > digit:
            digit = int(joltage)
            digit_idx = idx

    return digit, digit_idx


def solve_part_2(input_file: str, digits: int):
    max_joltage = 0

    for bank in parser(input_file):
        bank_digits: list[int] = []
        digit_idx = 0
        cum_digit_idx = 0
        for i in range(digits - 1):
            digit, digit_idx = find_biggest_digit(bank, digits - i, cum_digit_idx)
            cum_digit_idx += 1 + digit_idx

            bank_digits.append(digit)
        bank_digits.append(max([int(joltage) for joltage in bank[cum_digit_idx:]]))

        max_joltage += sum([d * pow(10, len(bank_digits) - i - 1) for (i, d) in enumerate(bank_digits)])

    return max_joltage


if __name__ == "__main__":
    # print(solve("day-3/example.txt"))
    # print(solve_part_2("day-3/example.txt", 12))
    print(solve("day-3/input.txt"))
    print(solve_part_2("day-3/input.txt", 12))
    # print(solve_part_2("day-3/test.txt", 12))
