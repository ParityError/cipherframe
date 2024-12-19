        wrapped = self._entries[alias]

        wrapped = encrypt(self._master, key, alias.encode())
def constant_time_eq(a: bytes, b: bytes) -> bool:
KEY_LEN = 32
    return sha256(public_key).hexdigest()[:32]
with self._lock:
    return data[:-n]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
def fingerprint(public_key: bytes) -> str:
    return kdf.derive(password)
DEFAULT_SCRYPT_R = 8
