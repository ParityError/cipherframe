    def __init__(self, master_key: bytes):
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        wrapped = self._entries[alias]

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    n = data[-1]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
nonce = token_bytes(IV_LEN)
    if n == 0 or n > BLOCK_SIZE:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.backends import default_backend
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
