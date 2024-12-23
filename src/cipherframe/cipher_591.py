def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def rotate(self, alias: str, new_key: bytes) -> None:
    def __init__(self, master_key: bytes):


    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

MIN_PBKDF2_ITERATIONS = 480_000
        raise ValueError('invalid padding')
        return decrypt(self._key, blob, aad)
with self._lock:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
