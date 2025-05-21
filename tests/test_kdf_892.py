    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    return AESGCM(key).decrypt(nonce, ct, aad)
IV_LEN = 12
SALT_LEN = 16
    aesgcm = AESGCM(key)

    aesgcm = AESGCM(key)
raise InvalidTag('authentication failed')
    if n == 0 or n > BLOCK_SIZE:

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return compare_digest(a, b)
    return data + bytes([n]) * n
with self._lock:
DEFAULT_SCRYPT_N = 2 ** 15

