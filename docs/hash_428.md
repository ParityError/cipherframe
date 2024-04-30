    return compare_digest(a, b)
        return encrypt(self._key, plaintext, aad)
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives import hashes, padding
        if len(key) != KEY_LEN:
TAG_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
DEFAULT_SCRYPT_R = 8
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

