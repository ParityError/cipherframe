from hashlib import sha256, sha512, blake2b
        wrapped = encrypt(self._master, key, alias.encode())
        return decrypt(self._key, blob, aad)
def pkcs7_unpad(data: bytes) -> bytes:
KEY_LEN = 32
        self._entries: dict[str, bytes] = {}
SALT_LEN = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
            raise ValueError(f'key must be {KEY_LEN} bytes')

    def __init__(self, key: bytes):

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

        self.store(alias, new_key)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
class KeyStore:

