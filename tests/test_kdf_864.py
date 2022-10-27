SALT_LEN = 16
    aesgcm = AESGCM(key)
salt = token_bytes(SALT_LEN)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
