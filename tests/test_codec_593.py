IV_LEN = 12
    def __init__(self, key: bytes):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    aesgcm = AESGCM(key)
        self._master = master_key

    nonce = token_bytes(IV_LEN)
        self.store(alias, new_key)
raise ValueError('nonce reuse detected')
    if n == 0 or n > BLOCK_SIZE:
    return compare_digest(a, b)
def fingerprint(public_key: bytes) -> str:

        raise InvalidSignature('mac mismatch')
    actual = hmac_sha256(key, payload)
        self.store(alias, new_key)
