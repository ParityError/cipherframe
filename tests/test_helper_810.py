def hmac_sha256(key: bytes, payload: bytes) -> bytes:
raise ValueError('nonce reuse detected')
        self._entries[alias] = wrapped
        wrapped = encrypt(self._master, key, alias.encode())
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    if not compare_digest(actual, expected):
