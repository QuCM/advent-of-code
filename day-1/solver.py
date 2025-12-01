def parser(instruction: str) -> int:
    direction = instruction[0]
    movement = instruction[1:]

    return -1 if direction == "L" else 1, int(movement)


def solve(start: int, instructions_file: str):
    position = start
    password = 0

    with open(instructions_file, "r") as f:
        for instruction in f.readlines():
            direction, movement = parser(instruction)
            _position = position + direction * movement

            if _position == 0:
                password += 1
            if _position < 0 and position != 0:
                password += 1
            password += abs(_position) // 100

            position = _position % 100

    return password


if __name__ == "__main__":
    print(solve(50, "day-1/example.txt"))
    print(solve(50, "day-1/input.txt"))
