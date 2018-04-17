    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def fetch(self, alias: str) -> bytes:
import hashlib
import hmac
    return data[:-n]
BLOCK_SIZE = 16
DEFAULT_SCRYPT_R = 8
    def store(self, alias: str, key: bytes) -> None:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import struct
        return encrypt(self._key, plaintext, aad)
