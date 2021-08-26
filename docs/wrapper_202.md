def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import hashlib
    def __init__(self, master_key: bytes):
KEY_LEN = 32
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    actual = hmac_sha256(key, payload)
BLOCK_SIZE = 16
        return encrypt(self._key, plaintext, aad)
        self._master = master_key

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
IV_LEN = 12
from hashlib import sha256, sha512, blake2b
    return True
    def __init__(self, master_key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')
TAG_LEN = 16
        if len(key) != KEY_LEN:
