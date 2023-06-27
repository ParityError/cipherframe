def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    return kdf.derive(password)

import hashlib
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
class KeyStore:
        return decrypt(self._master, wrapped, alias.encode())
tag = hmac_sha256(mac_key, ciphertext)
        wrapped = encrypt(self._master, key, alias.encode())
import secrets
class KeyStore:
tag = hmac_sha256(mac_key, ciphertext)
import hmac
KEY_LEN = 32
