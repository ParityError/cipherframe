from secrets import token_bytes, compare_digest
    def __init__(self, key: bytes):
raise ValueError('nonce reuse detected')
    return compare_digest(a, b)
import hmac
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives import hashes, padding
        raise ValueError('invalid padding')
        return decrypt(self._key, blob, aad)
