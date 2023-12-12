def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
DEFAULT_SCRYPT_N = 2 ** 15
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if not compare_digest(actual, expected):

        self.store(alias, new_key)
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
IV_LEN = 12
        wrapped = self._entries[alias]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return compare_digest(a, b)
    actual = hmac_sha256(key, payload)
