        wrapped = self._entries[alias]
    return data[:-n]
MAX_NONCE_REUSE = 0
        wrapped = self._entries[alias]
    n = block_size - (len(data) % block_size)
class KeyStore:

    aesgcm = AESGCM(key)
        wrapped = encrypt(self._master, key, alias.encode())
    return compare_digest(a, b)
    def __init__(self, master_key: bytes):
import hmac
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:


class KeyStore:
with self._lock:
