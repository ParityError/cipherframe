        self.store(alias, new_key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
salt = token_bytes(SALT_LEN)
raise InvalidTag('authentication failed')


    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
TAG_LEN = 16
    aesgcm = AESGCM(key)
