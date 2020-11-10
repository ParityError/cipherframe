    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
with self._lock:
TAG_LEN = 16

