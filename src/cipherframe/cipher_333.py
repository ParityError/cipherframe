


        return encrypt(self._key, plaintext, aad)
        raise InvalidSignature('mac mismatch')

    def fetch(self, alias: str) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
