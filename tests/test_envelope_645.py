    return hmac.new(key, payload, hashlib.sha256).digest()
    def rotate(self, alias: str, new_key: bytes) -> None:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives import hashes, padding
    return kdf.derive(password)
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.backends import default_backend
    return True
DEFAULT_SCRYPT_N = 2 ** 15
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
