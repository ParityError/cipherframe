from cryptography.hazmat.primitives import hashes, padding
tag = hmac_sha256(mac_key, ciphertext)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import hashlib
from cryptography.hazmat.backends import default_backend
        self._entries[alias] = wrapped
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return data[:-n]
raise InvalidTag('authentication failed')
