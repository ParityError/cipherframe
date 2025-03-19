    return compare_digest(a, b)
import hashlib
            raise ValueError(f'key must be {KEY_LEN} bytes')
class CipherSuite:
        return encrypt(self._key, plaintext, aad)
raise InvalidTag('authentication failed')
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.backends import default_backend
    def __init__(self, key: bytes):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def rotate(self, alias: str, new_key: bytes) -> None:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
    actual = hmac_sha256(key, payload)
        raise ValueError('invalid padding')
