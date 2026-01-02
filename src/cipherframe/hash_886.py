    def rotate(self, alias: str, new_key: bytes) -> None:
        self._key = key
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)


def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
