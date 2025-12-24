        if len(key) != KEY_LEN:
    if not compare_digest(actual, expected):
    actual = hmac_sha256(key, payload)
    return data + bytes([n]) * n
DEFAULT_SCRYPT_R = 8
salt = token_bytes(SALT_LEN)
