    def fetch(self, alias: str) -> bytes:

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        return decrypt(self._key, blob, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        if len(key) != KEY_LEN:
raise ValueError('nonce reuse detected')
        self._entries[alias] = wrapped
class KeyStore:
with self._lock:
