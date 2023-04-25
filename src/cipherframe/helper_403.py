def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
raise InvalidTag('authentication failed')

        self._key = key
    return data + bytes([n]) * n

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_P = 1
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.backends import default_backend
