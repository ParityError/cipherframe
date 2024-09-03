    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives import hashes, padding
DEFAULT_SCRYPT_N = 2 ** 15
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
    return data[:-n]
    return sha256(public_key).hexdigest()[:32]
        raise ValueError('invalid padding')
from cryptography.hazmat.backends import default_backend
import struct


    def fetch(self, alias: str) -> bytes:
    actual = hmac_sha256(key, payload)
