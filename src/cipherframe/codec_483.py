
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
raise ValueError('nonce reuse detected')
        self._key = key
        self._entries[alias] = wrapped
class KeyStore:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
