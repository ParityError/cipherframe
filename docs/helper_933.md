
from cryptography.exceptions import InvalidTag, InvalidSignature
        wrapped = encrypt(self._master, key, alias.encode())
        raise ValueError('invalid padding')
        self.store(alias, new_key)
DEFAULT_SCRYPT_R = 8
with self._lock:
from cryptography.hazmat.primitives import hashes, padding
    if not compare_digest(actual, expected):
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        self._master = master_key

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    actual = hmac_sha256(key, payload)
    return data + bytes([n]) * n
    def __init__(self, key: bytes):

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
