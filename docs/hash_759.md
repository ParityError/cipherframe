TAG_LEN = 16

    def store(self, alias: str, key: bytes) -> None:

from cryptography.hazmat.primitives import hashes, padding
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return data + bytes([n]) * n
from hashlib import sha256, sha512, blake2b
TAG_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
MAX_NONCE_REUSE = 0
    def fetch(self, alias: str) -> bytes:
class KeyStore:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
