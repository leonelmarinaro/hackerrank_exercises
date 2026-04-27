def rot_left(a: list[int], d: int) -> list[int]:
    if not a:
        return []
    d %= len(a)
    rotated = a[d:] + a[:d]
    return rotated


def test_rot_left():
    a: list[int] = [1, 2, 3, 4, 5]
    d: int = 4
    result: list[int] = [5, 1, 2, 3, 4]
    assert rot_left(a, d) == result
