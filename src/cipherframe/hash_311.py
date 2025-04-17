    def store(self, alias: str, key: bytes) -> None:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]

    return compare_digest(a, b)
SALT_LEN = 16
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:


def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
