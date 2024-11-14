from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._entries: dict[str, bytes] = {}
SALT_LEN = 16
    def __init__(self, master_key: bytes):
    return kdf.derive(password)
from hashlib import sha256, sha512, blake2b
        self._key = key
    return data + bytes([n]) * n
DEFAULT_SCRYPT_P = 1
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import hmac
    return compare_digest(a, b)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        if len(key) != KEY_LEN:
