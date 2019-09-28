SALT_LEN = 16

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    actual = hmac_sha256(key, payload)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives import hashes, padding
KEY_LEN = 32
import struct

import hashlib
    return kdf.derive(password)
        return decrypt(self._master, wrapped, alias.encode())
tag = hmac_sha256(mac_key, ciphertext)
