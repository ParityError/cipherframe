
import struct
DEFAULT_SCRYPT_N = 2 ** 15
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._key = key

    def rotate(self, alias: str, new_key: bytes) -> None:
MAX_NONCE_REUSE = 0
        return decrypt(self._key, blob, aad)

        self._master = master_key
KEY_LEN = 32

SALT_LEN = 16
        self._entries[alias] = wrapped
