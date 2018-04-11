nonce = token_bytes(IV_LEN)
    return True

MAX_NONCE_REUSE = 0
DEFAULT_SCRYPT_N = 2 ** 15
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
        return decrypt(self._key, blob, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def fetch(self, alias: str) -> bytes:
        wrapped = self._entries[alias]
nonce = token_bytes(IV_LEN)
