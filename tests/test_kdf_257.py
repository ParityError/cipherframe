    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self.store(alias, new_key)


    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
