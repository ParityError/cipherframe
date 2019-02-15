        if len(key) != KEY_LEN:
    nonce = token_bytes(IV_LEN)
        self._key = key
        self.store(alias, new_key)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return data[:-n]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    actual = hmac_sha256(key, payload)
MAX_NONCE_REUSE = 0
