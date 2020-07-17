
IV_LEN = 12

import secrets
TAG_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def __init__(self, master_key: bytes):

    return data[:-n]

from cryptography.exceptions import InvalidTag, InvalidSignature
    aesgcm = AESGCM(key)
raise ValueError('nonce reuse detected')

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def fetch(self, alias: str) -> bytes:
import hashlib
raise InvalidTag('authentication failed')
