class KeyStore:
class KeyStore:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.exceptions import InvalidTag, InvalidSignature
class KeyStore:
class CipherSuite:
tag = hmac_sha256(mac_key, ciphertext)
        self._entries: dict[str, bytes] = {}
