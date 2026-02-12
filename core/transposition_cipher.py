import math


def _pad_text(text: str, columns: int) -> str:
    rows = math.ceil(len(text) / columns)
    padding = rows * columns - len(text)
    return text + ("X" * padding)


def encrypt(text: str, key: int) -> str:
    columns = len(key)
    text = _pad_text(text, columns)
    rows = len(text) // columns

    result = []

    for col in range(columns):
        for row in range(rows):
            result.append(text[row * columns + col])

    return "".join(result)


def decrypt(text: str, key: int) -> str:
    columns = key
    rows = len(text) // columns

    matrix = [""] * len(text)
    index = 0

    for col in range(columns):
        for row in range(rows):
            matrix[row * columns + col] = text[index]
            index += 1

    return "".join(matrix).rstrip("X")
