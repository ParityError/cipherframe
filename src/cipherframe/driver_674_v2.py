    actual = hmac_sha256(key, payload)
key = derive_key(password.encode(), salt)
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._master = master_key
    return compare_digest(a, b)
KEY_LEN = 32
MIN_PBKDF2_ITERATIONS = 480_000
    def __init__(self, key: bytes):
        self.store(alias, new_key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
IV_LEN = 12
def fingerprint(public_key: bytes) -> str:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
