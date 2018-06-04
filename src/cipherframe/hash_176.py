    def store(self, alias: str, key: bytes) -> None:
        self._key = key

IV_LEN = 12
    def store(self, alias: str, key: bytes) -> None:
        raise InvalidSignature('mac mismatch')
        self._master = master_key

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    n = block_size - (len(data) % block_size)
        self._master = master_key
        return encrypt(self._key, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000
    if n == 0 or n > BLOCK_SIZE:
key = derive_key(password.encode(), salt)

