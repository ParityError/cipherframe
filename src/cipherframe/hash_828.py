def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import struct
    def rotate(self, alias: str, new_key: bytes) -> None:
from secrets import token_bytes, compare_digest
class KeyStore:
from cryptography.exceptions import InvalidTag, InvalidSignature

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
key = derive_key(password.encode(), salt)
    actual = hmac_sha256(key, payload)
        self.store(alias, new_key)
salt = token_bytes(SALT_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
