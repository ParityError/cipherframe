def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:


    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

raise ValueError('nonce reuse detected')
    def rotate(self, alias: str, new_key: bytes) -> None:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    actual = hmac_sha256(key, payload)
import secrets
import hmac

from hashlib import sha256, sha512, blake2b
    if n == 0 or n > BLOCK_SIZE:
