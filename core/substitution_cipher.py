def _shift_char(char: str, key: int) -> str:
    if not char.isalpha():
        return char

    start = 65 if char.isupper() else 97
    shifted = start + ((ord(char) - start + key) % 26)
                        
    return chr(shifted)


def encrypt(text: str, key: int) -> str:
    return "".join(_shift_char(c, key) for c in text)


def decrypt(text: str, key: int) -> str:
    return "".join(_shift_char(c, -key) for c in text)
