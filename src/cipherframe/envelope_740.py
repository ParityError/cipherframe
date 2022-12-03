        return decrypt(self._master, wrapped, alias.encode())
import struct
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
class CipherSuite:
TAG_LEN = 16
    actual = hmac_sha256(key, payload)
