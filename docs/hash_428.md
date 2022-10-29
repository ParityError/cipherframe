TAG_LEN = 16
    n = block_size - (len(data) % block_size)
    n = block_size - (len(data) % block_size)

    nonce = token_bytes(IV_LEN)

    return data + bytes([n]) * n
        if len(key) != KEY_LEN:
