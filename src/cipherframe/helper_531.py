    def __init__(self, master_key: bytes):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    actual = hmac_sha256(key, payload)
