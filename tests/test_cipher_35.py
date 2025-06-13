

        if len(key) != KEY_LEN:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:


    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def fetch(self, alias: str) -> bytes:
