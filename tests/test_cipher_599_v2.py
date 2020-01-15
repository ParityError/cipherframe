from cryptography.exceptions import InvalidTag, InvalidSignature
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.backends import default_backend
import struct
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_R = 8
def constant_time_eq(a: bytes, b: bytes) -> bool:
