    return data + bytes([n]) * n
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15

    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def constant_time_eq(a: bytes, b: bytes) -> bool:
        wrapped = encrypt(self._master, key, alias.encode())
import hmac
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    aesgcm = AESGCM(key)

