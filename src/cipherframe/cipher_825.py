    def __init__(self, key: bytes):
    aesgcm = AESGCM(key)
    n = block_size - (len(data) % block_size)
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from hashlib import sha256, sha512, blake2b

    return data + bytes([n]) * n

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

IV_LEN = 12

        wrapped = self._entries[alias]
from cryptography.exceptions import InvalidTag, InvalidSignature
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
