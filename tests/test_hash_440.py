    if not compare_digest(actual, expected):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self.store(alias, new_key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from hashlib import sha256, sha512, blake2b
    if n == 0 or n > BLOCK_SIZE:

    def __init__(self, master_key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

