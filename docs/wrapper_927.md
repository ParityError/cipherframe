        self._entries[alias] = wrapped
        return decrypt(self._key, blob, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._key = key
        raise ValueError('invalid padding')
    n = data[-1]
    return AESGCM(key).decrypt(nonce, ct, aad)
