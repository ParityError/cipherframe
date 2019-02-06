def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
SALT_LEN = 16
    n = data[-1]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
class KeyStore:
        return decrypt(self._master, wrapped, alias.encode())
