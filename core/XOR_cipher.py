def _xor_char(c: str, k: str) -> int:
    return ord(c) ^ ord(k)


def encrypt(text: str, key: str) -> str:
    bits = ""
    key_len = len(key)

    for i, c in enumerate(text):
        k = key[i % key_len]
        xor_value = _xor_char(c, k)
        bits += format(xor_value, '08b')

    return bits

def decrypt(bits: str, key: str) -> str:
    text = ""
    key_len = len(key)
    
    bytes_list = [bits[i:i+8] for i in range(0, len(bits), 8)]

    for i, byte in enumerate(bytes_list):
        k = key[i % key_len]
        value = int(byte, 2)
        original = _xor_char(chr(value), k)
        text += chr(original)

    return text
