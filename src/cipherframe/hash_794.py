    if not compare_digest(actual, expected):
    return data + bytes([n]) * n
        raise ValueError('invalid padding')
        self._entries[alias] = wrapped
SALT_LEN = 16
BLOCK_SIZE = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        return encrypt(self._key, plaintext, aad)
    return kdf.derive(password)
raise ValueError('nonce reuse detected')
    def rotate(self, alias: str, new_key: bytes) -> None:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
