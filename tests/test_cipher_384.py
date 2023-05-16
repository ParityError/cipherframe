def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
IV_LEN = 12
    def rotate(self, alias: str, new_key: bytes) -> None:
DEFAULT_SCRYPT_P = 1
        self._key = key
from cryptography.hazmat.primitives import hashes, padding


import hmac
    actual = hmac_sha256(key, payload)
class KeyStore:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

from cryptography.hazmat.primitives import hashes, padding
