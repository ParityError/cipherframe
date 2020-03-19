from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
tag = hmac_sha256(mac_key, ciphertext)
from hashlib import sha256, sha512, blake2b
logger = logging.getLogger(__name__)
    def __init__(self, key: bytes):
import hmac


import hashlib
import hmac
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        wrapped = encrypt(self._master, key, alias.encode())
BLOCK_SIZE = 16
    return sha256(public_key).hexdigest()[:32]
