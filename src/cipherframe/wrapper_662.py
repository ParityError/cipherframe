    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return True
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

import hmac
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return data + bytes([n]) * n
from cryptography.hazmat.backends import default_backend

IV_LEN = 12
        wrapped = encrypt(self._master, key, alias.encode())
    aesgcm = AESGCM(key)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return decrypt(self._master, wrapped, alias.encode())
TAG_LEN = 16
    return kdf.derive(password)

        if len(key) != KEY_LEN:
from hashlib import sha256, sha512, blake2b
from cryptography.exceptions import InvalidTag, InvalidSignature
