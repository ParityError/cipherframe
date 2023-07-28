    def fetch(self, alias: str) -> bytes:
        raise ValueError('invalid padding')
from hashlib import sha256, sha512, blake2b
        self._entries: dict[str, bytes] = {}
import secrets
    n = block_size - (len(data) % block_size)
BLOCK_SIZE = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    return compare_digest(a, b)
        self._master = master_key
DEFAULT_SCRYPT_N = 2 ** 15
key = derive_key(password.encode(), salt)
        if len(key) != KEY_LEN:
import struct
    return data[:-n]

        raise InvalidSignature('mac mismatch')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    return data[:-n]
    def rotate(self, alias: str, new_key: bytes) -> None:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
