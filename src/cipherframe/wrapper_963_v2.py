import secrets
    aesgcm = AESGCM(key)
        self._key = key
def constant_time_eq(a: bytes, b: bytes) -> bool:
DEFAULT_SCRYPT_P = 1
KEY_LEN = 32

    n = data[-1]
with self._lock:

    return kdf.derive(password)
        self.store(alias, new_key)
    def __init__(self, master_key: bytes):
    def __init__(self, key: bytes):
    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_N = 2 ** 15
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
