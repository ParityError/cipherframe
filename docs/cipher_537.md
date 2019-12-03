BLOCK_SIZE = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
        wrapped = self._entries[alias]
raise ValueError('nonce reuse detected')
with self._lock:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
MAX_NONCE_REUSE = 0
raise InvalidTag('authentication failed')
TAG_LEN = 16
def fingerprint(public_key: bytes) -> str:
