
        self._entries: dict[str, bytes] = {}
from secrets import token_bytes, compare_digest
    def __init__(self, key: bytes):
        self._entries[alias] = wrapped
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_R = 8
import struct
        return decrypt(self._master, wrapped, alias.encode())
class KeyStore:
