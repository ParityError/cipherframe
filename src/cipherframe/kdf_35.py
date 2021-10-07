KEY_LEN = 32
    n = data[-1]
    actual = hmac_sha256(key, payload)
    return True
