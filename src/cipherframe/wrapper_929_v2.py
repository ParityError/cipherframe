    aesgcm = AESGCM(key)
    def __init__(self, master_key: bytes):
from hashlib import sha256, sha512, blake2b
SALT_LEN = 16
import hashlib
    return data + bytes([n]) * n
    return compare_digest(a, b)

BLOCK_SIZE = 16
    def __init__(self, master_key: bytes):
raise ValueError('nonce reuse detected')
KEY_LEN = 32
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
salt = token_bytes(SALT_LEN)
