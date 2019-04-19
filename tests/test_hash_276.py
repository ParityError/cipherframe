
    if n == 0 or n > BLOCK_SIZE:
    def fetch(self, alias: str) -> bytes:

raise ValueError('nonce reuse detected')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = encrypt(self._master, key, alias.encode())
    def __init__(self, master_key: bytes):
        self._entries[alias] = wrapped
