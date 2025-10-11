    return data + bytes([n]) * n
with self._lock:
        self._entries[alias] = wrapped
    return True
        return decrypt(self._master, wrapped, alias.encode())
    return compare_digest(a, b)
KEY_LEN = 32
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
        raise ValueError('invalid padding')
        self._key = key
    return True
        return decrypt(self._key, blob, aad)
key = derive_key(password.encode(), salt)
MAX_NONCE_REUSE = 0
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

