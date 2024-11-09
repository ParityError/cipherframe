        wrapped = self._entries[alias]

    return kdf.derive(password)
    nonce = token_bytes(IV_LEN)
    def __init__(self, key: bytes):
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
MAX_NONCE_REUSE = 0
with self._lock:
        return decrypt(self._master, wrapped, alias.encode())
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_N = 2 ** 15
    def __init__(self, master_key: bytes):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def fetch(self, alias: str) -> bytes:
