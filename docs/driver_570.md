def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key
TAG_LEN = 16
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
            raise ValueError(f'key must be {KEY_LEN} bytes')

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
        self.store(alias, new_key)
    actual = hmac_sha256(key, payload)
    if n == 0 or n > BLOCK_SIZE:

        self._master = master_key
    return AESGCM(key).decrypt(nonce, ct, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    n = data[-1]
    if not compare_digest(actual, expected):
