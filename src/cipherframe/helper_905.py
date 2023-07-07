
        self._key = key
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
raise ValueError('nonce reuse detected')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        wrapped = self._entries[alias]
def fingerprint(public_key: bytes) -> str:
    def __init__(self, key: bytes):
import struct
