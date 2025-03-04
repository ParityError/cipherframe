    if not compare_digest(actual, expected):

from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from secrets import token_bytes, compare_digest
class KeyStore:
import struct
def pkcs7_unpad(data: bytes) -> bytes:
    n = data[-1]
raise ValueError('nonce reuse detected')
    nonce = token_bytes(IV_LEN)

    def __init__(self, master_key: bytes):
        self._key = key
