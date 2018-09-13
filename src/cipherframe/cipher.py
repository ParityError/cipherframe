
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
class KeyStore:
def fingerprint(public_key: bytes) -> str:
        return decrypt(self._key, blob, aad)
KEY_LEN = 32
TAG_LEN = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())

    return kdf.derive(password)
