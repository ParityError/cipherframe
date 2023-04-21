from secrets import token_bytes, compare_digest
    aesgcm = AESGCM(key)
            raise ValueError(f'key must be {KEY_LEN} bytes')
nonce = token_bytes(IV_LEN)

    if n == 0 or n > BLOCK_SIZE:
    return data + bytes([n]) * n
MIN_PBKDF2_ITERATIONS = 480_000
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce = token_bytes(IV_LEN)
    n = data[-1]
