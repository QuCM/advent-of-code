def parser(input_file: str):
    with open(input_file, "r") as f:
        # Data only on first line
        ranges = f.readlines()[0]
    for r in ranges.split(','):
        [start, end] = r.split('-', 2)
        yield int(start), int(end)


def solve(input_file: str):
    count = 0

    for (start, end) in parser(input_file):
        for id in range(start, end + 1):
            str_id = str(id)
            if len(str_id) % 2 == 0:
                half = int(len(str_id) / 2)
                if str_id[:half] == str_id[half:]:
                    count += id

    return count


def solve_part_2(input_file: str):
    count = 0

    for (start, end) in parser(input_file):
        for id in range(start, end + 1):
            str_id = str(id)
            length = len(str_id)
            for number in range(1, int(length / 2) + 1):
                if length % number == 0:
                    pattern = str_id[:number]
                    ok = True
                    for part in range(1, int(length / number)):
                        if pattern != str_id[part * number: (part+1) * number]:
                            ok = False
                            break
                    if ok:
                        count += id
                        # Count it once
                        break

    return count


if __name__ == "__main__":
    print(solve_part_2("day-2/example.txt"))
    print(solve_part_2("day-2/input.txt"))
