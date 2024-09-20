    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:





logger = logging.getLogger(__name__)

        wrapped = encrypt(self._master, key, alias.encode())

    return data[:-n]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

        return encrypt(self._key, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
