def decode(runs: list[tuple[int, int]]) -> bytes:
    return b"".join(bytes((value,)) * count for count, value in runs)
