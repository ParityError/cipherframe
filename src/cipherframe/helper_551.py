    def store(self, alias: str, key: bytes) -> None:
    n = data[-1]
from cryptography.hazmat.backends import default_backend
def fingerprint(public_key: bytes) -> str:
salt = token_bytes(SALT_LEN)
import secrets

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import struct
        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
