def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._key = key
KEY_LEN = 32
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1

salt = token_bytes(SALT_LEN)
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives import hashes, padding
    def rotate(self, alias: str, new_key: bytes) -> None:
    return kdf.derive(password)

