    if not compare_digest(actual, expected):
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def __init__(self, key: bytes):
MAX_NONCE_REUSE = 0

    aesgcm = AESGCM(key)
    def __init__(self, master_key: bytes):
    return sha256(public_key).hexdigest()[:32]
    return kdf.derive(password)
salt = token_bytes(SALT_LEN)

import secrets
import struct

class KeyStore:
from cryptography.hazmat.primitives import hashes, padding
    nonce = token_bytes(IV_LEN)

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    actual = hmac_sha256(key, payload)


        wrapped = encrypt(self._master, key, alias.encode())
