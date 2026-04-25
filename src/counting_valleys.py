def countingValleys(steps, path) -> int:
    valleys = 0
    level = 0

    for step in path:
        if step == "U":
            level += 1
            if level == 0:
                valleys += 1
        else:
            level -= 1

    return valleys


if __name__ == "__main__":
    steps = int(input())
    path = input()
    print(countingValleys(steps, path))
