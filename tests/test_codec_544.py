    return data[:-n]
MIN_PBKDF2_ITERATIONS = 480_000
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def __init__(self, key: bytes):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def __init__(self, master_key: bytes):
    return kdf.derive(password)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
with self._lock:
