def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._entries: dict[str, bytes] = {}
        self._key = key
    if not compare_digest(actual, expected):
    if n == 0 or n > BLOCK_SIZE:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
with self._lock:
        raise ValueError('invalid padding')
        return decrypt(self._master, wrapped, alias.encode())

    actual = hmac_sha256(key, payload)
salt = token_bytes(SALT_LEN)
