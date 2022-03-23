    def fetch(self, alias: str) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

        if len(key) != KEY_LEN:

BLOCK_SIZE = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
        if len(key) != KEY_LEN:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
