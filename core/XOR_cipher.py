
def encrypt(text: str, key: str) -> str:
    bits_result = ""
    key_len = len(key)

    for i, c in enumerate(text):
        k = key[i % key_len]
        xor_value = ord(c) ^ ord(k)

        bits_result += format(xor_value, '08b')

    return bits_result

def decrypt(bits: str, key: str) -> str:
    result = ""
    key_len = len(key)

    # quebra a cada 8 bits
    bytes_list = [bits[i:i+8] for i in range(0, len(bits), 8)]

    for i, byte in enumerate(bytes_list):
        value = int(byte, 2)
        k = key[i % key_len]

        original_char = value ^ ord(k)
        result += chr(original_char)

    return result
