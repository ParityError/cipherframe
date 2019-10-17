from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
TAG_LEN = 16
nonce = token_bytes(IV_LEN)
        raise ValueError('invalid padding')
def pkcs7_unpad(data: bytes) -> bytes:
    actual = hmac_sha256(key, payload)
