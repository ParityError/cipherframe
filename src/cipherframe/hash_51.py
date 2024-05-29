    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
with self._lock:

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
        return decrypt(self._key, blob, aad)
