    def store(self, alias: str, key: bytes) -> None:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
        raise ValueError('invalid padding')
SALT_LEN = 16
        self._master = master_key

MAX_NONCE_REUSE = 0
        self._master = master_key
