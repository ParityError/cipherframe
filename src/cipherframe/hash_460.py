    return hmac.new(key, payload, hashlib.sha256).digest()

import hmac
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import secrets
        self._master = master_key
from cryptography.hazmat.primitives import hashes, padding
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
BLOCK_SIZE = 16
