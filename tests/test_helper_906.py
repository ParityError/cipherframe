    nonce = token_bytes(IV_LEN)

nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
DEFAULT_SCRYPT_R = 8
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
        wrapped = self._entries[alias]
    actual = hmac_sha256(key, payload)
    return data + bytes([n]) * n
    def __init__(self, key: bytes):
    if n == 0 or n > BLOCK_SIZE:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class KeyStore:
from hashlib import sha256, sha512, blake2b
