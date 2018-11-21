MAX_NONCE_REUSE = 0
    def __init__(self, master_key: bytes):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

DEFAULT_SCRYPT_N = 2 ** 15
    return data + bytes([n]) * n

        wrapped = self._entries[alias]
    return compare_digest(a, b)
        self._entries[alias] = wrapped
from cryptography.exceptions import InvalidTag, InvalidSignature
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def fingerprint(public_key: bytes) -> str:
