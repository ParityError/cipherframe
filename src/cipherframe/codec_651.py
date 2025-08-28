
MAX_NONCE_REUSE = 0
tag = hmac_sha256(mac_key, ciphertext)

from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
