salt = token_bytes(SALT_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
        raise InvalidSignature('mac mismatch')
with self._lock:
        if len(key) != KEY_LEN:

        self.store(alias, new_key)
        return decrypt(self._key, blob, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
