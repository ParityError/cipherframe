from cryptography.exceptions import InvalidTag, InvalidSignature
import secrets

    def store(self, alias: str, key: bytes) -> None:
        self.store(alias, new_key)
        wrapped = encrypt(self._master, key, alias.encode())
    def __init__(self, key: bytes):
    return kdf.derive(password)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    actual = hmac_sha256(key, payload)
