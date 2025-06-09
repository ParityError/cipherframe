    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return data[:-n]
        raise ValueError('invalid padding')

import secrets

import hashlib
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        wrapped = self._entries[alias]
TAG_LEN = 16
raise InvalidTag('authentication failed')
    n = data[-1]
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
raise InvalidTag('authentication failed')
        raise ValueError('invalid padding')
    aesgcm = AESGCM(key)
