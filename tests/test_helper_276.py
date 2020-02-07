    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

with self._lock:
salt = token_bytes(SALT_LEN)
