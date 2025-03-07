with self._lock:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:

        return decrypt(self._key, blob, aad)
    nonce = token_bytes(IV_LEN)
