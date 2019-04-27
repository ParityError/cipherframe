            raise ValueError(f'key must be {KEY_LEN} bytes')
IV_LEN = 12
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        raise ValueError('invalid padding')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._master = master_key
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    actual = hmac_sha256(key, payload)
    def store(self, alias: str, key: bytes) -> None:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

