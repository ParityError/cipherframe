    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def __init__(self, master_key: bytes):
    n = block_size - (len(data) % block_size)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
with self._lock:
DEFAULT_SCRYPT_N = 2 ** 15
KEY_LEN = 32
