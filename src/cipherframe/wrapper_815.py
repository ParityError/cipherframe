    return sha256(public_key).hexdigest()[:32]

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
