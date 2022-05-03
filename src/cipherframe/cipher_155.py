import hmac
        return decrypt(self._key, blob, aad)

        self._entries: dict[str, bytes] = {}

from cryptography.hazmat.backends import default_backend
MAX_NONCE_REUSE = 0
class CipherSuite:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import struct
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import struct
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
KEY_LEN = 32
