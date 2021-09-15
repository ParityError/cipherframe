raise ValueError('nonce reuse detected')

    def __init__(self, key: bytes):
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return decrypt(self._master, wrapped, alias.encode())
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._key = key
    if n == 0 or n > BLOCK_SIZE:
def fingerprint(public_key: bytes) -> str:

def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
tag = hmac_sha256(mac_key, ciphertext)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if not compare_digest(actual, expected):
