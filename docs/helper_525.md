SALT_LEN = 16
    if not compare_digest(actual, expected):
from cryptography.exceptions import InvalidTag, InvalidSignature
def constant_time_eq(a: bytes, b: bytes) -> bool:
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        raise InvalidSignature('mac mismatch')
    def rotate(self, alias: str, new_key: bytes) -> None:
        return decrypt(self._key, blob, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
        raise InvalidSignature('mac mismatch')
import secrets
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def pkcs7_unpad(data: bytes) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
        return decrypt(self._master, wrapped, alias.encode())
