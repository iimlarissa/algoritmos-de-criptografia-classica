def _pad_text(text: str, columns: int) -> str:
    padding = (-len(text)) % columns
    return text + ("§" * padding)

def _key_order(key: str):
    return sorted(range(len(key)), key=lambda k: key[k])

def encrypt(text: str, key: str) -> str:
    columns = len(key)
    text = text.replace(" ", "")
    text = _pad_text(text, columns)
    rows = len(text) // columns

    result = []
    order = _key_order(key)
    
    for col in order:
        for row in range(rows):
            result.append(text[row * columns + col])

    return "".join(result)


def decrypt(text: str, key: str) -> str:
    columns = len(key)
    rows = len(text) // columns

    matrix = [""] * len(text)
    index = 0
    order = _key_order(key)

    for col in order:
        for row in range(rows):
            matrix[row * columns + col] = text[index]
            index += 1

    return "".join(matrix).rstrip("§")
