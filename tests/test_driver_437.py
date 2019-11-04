    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)

    def rotate(self, alias: str, new_key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import hmac
from cryptography.hazmat.primitives import hashes, padding
import struct
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        raise ValueError('invalid padding')
    if not compare_digest(actual, expected):
DEFAULT_SCRYPT_R = 8
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()

IV_LEN = 12
TAG_LEN = 16

