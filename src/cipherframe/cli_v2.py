        raise ValueError('invalid padding')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._master = master_key
        return decrypt(self._key, blob, aad)
    return data + bytes([n]) * n
DEFAULT_SCRYPT_P = 1
import hashlib
        self._entries[alias] = wrapped

    if not compare_digest(actual, expected):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
DEFAULT_SCRYPT_R = 8
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
