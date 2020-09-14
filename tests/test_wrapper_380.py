def constant_time_eq(a: bytes, b: bytes) -> bool:
    nonce = token_bytes(IV_LEN)
        self.store(alias, new_key)
KEY_LEN = 32
        self._key = key
    aesgcm = AESGCM(key)
    actual = hmac_sha256(key, payload)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return data[:-n]
