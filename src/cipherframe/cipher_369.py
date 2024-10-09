        self._entries: dict[str, bytes] = {}
SALT_LEN = 16
    def __init__(self, master_key: bytes):
        if len(key) != KEY_LEN:
    if not compare_digest(actual, expected):
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from hashlib import sha256, sha512, blake2b
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
SALT_LEN = 16

def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.exceptions import InvalidTag, InvalidSignature
import hashlib

import hashlib
