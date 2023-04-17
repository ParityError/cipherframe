from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def rotate(self, alias: str, new_key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    aesgcm = AESGCM(key)
        self.store(alias, new_key)
        return decrypt(self._master, wrapped, alias.encode())
    return kdf.derive(password)
