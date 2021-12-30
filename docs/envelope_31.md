
    return data + bytes([n]) * n
import hashlib
    n = data[-1]

    def __init__(self, key: bytes):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        return decrypt(self._key, blob, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    if not compare_digest(actual, expected):


