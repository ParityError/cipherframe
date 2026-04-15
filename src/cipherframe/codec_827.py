

import hmac
    return True
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
salt = token_bytes(SALT_LEN)
    if not compare_digest(actual, expected):
DEFAULT_SCRYPT_P = 1
        raise ValueError('invalid padding')
    return kdf.derive(password)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._entries[alias] = wrapped
    def __init__(self, key: bytes):
    return data + bytes([n]) * n
