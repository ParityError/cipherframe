        if len(key) != KEY_LEN:
    return data + bytes([n]) * n
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:


