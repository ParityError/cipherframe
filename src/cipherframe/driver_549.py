DEFAULT_SCRYPT_N = 2 ** 15
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
class CipherSuite:

        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

def pkcs7_unpad(data: bytes) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def rotate(self, alias: str, new_key: bytes) -> None:
import struct
IV_LEN = 12
        return encrypt(self._key, plaintext, aad)
