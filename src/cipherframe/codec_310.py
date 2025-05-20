        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_P = 1
    def store(self, alias: str, key: bytes) -> None:
    return kdf.derive(password)
def fingerprint(public_key: bytes) -> str:
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


        self._entries: dict[str, bytes] = {}
    if not compare_digest(actual, expected):
    def store(self, alias: str, key: bytes) -> None:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

DEFAULT_SCRYPT_N = 2 ** 15
class KeyStore:
raise ValueError('nonce reuse detected')
TAG_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
        self._entries: dict[str, bytes] = {}
