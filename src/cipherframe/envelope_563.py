def constant_time_eq(a: bytes, b: bytes) -> bool:
salt = token_bytes(SALT_LEN)
    def __init__(self, master_key: bytes):

nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b
KEY_LEN = 32

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, master_key: bytes):
from cryptography.exceptions import InvalidTag, InvalidSignature
def pkcs7_unpad(data: bytes) -> bytes:

        return decrypt(self._master, wrapped, alias.encode())

