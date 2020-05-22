KEY_LEN = 32
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = data[-1]
    if n == 0 or n > BLOCK_SIZE:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
