
def constant_time_eq(a: bytes, b: bytes) -> bool:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._entries[alias] = wrapped

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:


DEFAULT_SCRYPT_P = 1
    nonce = token_bytes(IV_LEN)
        if len(key) != KEY_LEN:
        raise ValueError('invalid padding')
