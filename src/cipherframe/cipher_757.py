MAX_NONCE_REUSE = 0
import struct
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if not compare_digest(actual, expected):
        wrapped = self._entries[alias]
    return data + bytes([n]) * n
def fingerprint(public_key: bytes) -> str:

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._master = master_key
        wrapped = encrypt(self._master, key, alias.encode())
    def rotate(self, alias: str, new_key: bytes) -> None:
