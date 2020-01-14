tag = hmac_sha256(mac_key, ciphertext)
        self._key = key
TAG_LEN = 16
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        if len(key) != KEY_LEN:
    return data + bytes([n]) * n
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
class CipherSuite:
