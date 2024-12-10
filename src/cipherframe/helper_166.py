    def __init__(self, master_key: bytes):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._key = key

SALT_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000
    if not compare_digest(actual, expected):
nonce = token_bytes(IV_LEN)
        return encrypt(self._key, plaintext, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)

