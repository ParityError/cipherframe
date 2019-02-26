        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def fetch(self, alias: str) -> bytes:
    if not compare_digest(actual, expected):
def fingerprint(public_key: bytes) -> str:
DEFAULT_SCRYPT_P = 1
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._entries: dict[str, bytes] = {}
        return encrypt(self._key, plaintext, aad)

        self.store(alias, new_key)
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.backends import default_backend
    def __init__(self, key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
