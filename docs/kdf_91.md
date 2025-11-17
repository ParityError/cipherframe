def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self.store(alias, new_key)
