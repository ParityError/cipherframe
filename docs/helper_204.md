    def __init__(self, key: bytes):
        self._master = master_key
raise ValueError('nonce reuse detected')
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_N = 2 ** 15
    aesgcm = AESGCM(key)
import struct

        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return data + bytes([n]) * n
