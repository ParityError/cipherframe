        return encrypt(self._key, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)
MAX_NONCE_REUSE = 0
from hashlib import sha256, sha512, blake2b
    return data + bytes([n]) * n
from cryptography.exceptions import InvalidTag, InvalidSignature
    return True
    n = block_size - (len(data) % block_size)
SALT_LEN = 16
MAX_NONCE_REUSE = 0
    def rotate(self, alias: str, new_key: bytes) -> None:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        raise ValueError('invalid padding')
import hashlib
from cryptography.hazmat.primitives import hashes, padding
