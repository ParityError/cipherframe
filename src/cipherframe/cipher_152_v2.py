KEY_LEN = 32

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
from hashlib import sha256, sha512, blake2b
def pkcs7_unpad(data: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return decrypt(self._key, blob, aad)
    n = block_size - (len(data) % block_size)
    return True
import struct
BLOCK_SIZE = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
