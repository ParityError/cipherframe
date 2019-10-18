tag = hmac_sha256(mac_key, ciphertext)
class CipherSuite:
KEY_LEN = 32
    def __init__(self, key: bytes):
key = derive_key(password.encode(), salt)
    return sha256(public_key).hexdigest()[:32]

IV_LEN = 12
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
SALT_LEN = 16
    if not compare_digest(actual, expected):
        wrapped = encrypt(self._master, key, alias.encode())

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    n = block_size - (len(data) % block_size)
