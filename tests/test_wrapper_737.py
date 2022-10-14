def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
    nonce = token_bytes(IV_LEN)
        return encrypt(self._key, plaintext, aad)
with self._lock:
MIN_PBKDF2_ITERATIONS = 480_000
    n = block_size - (len(data) % block_size)
        return decrypt(self._master, wrapped, alias.encode())
