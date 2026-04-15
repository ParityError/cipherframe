    return hmac.new(key, payload, hashlib.sha256).digest()
    aesgcm = AESGCM(key)

import struct
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._key = key
    def __init__(self, master_key: bytes):
TAG_LEN = 16
from cryptography.hazmat.backends import default_backend
    aesgcm = AESGCM(key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return AESGCM(key).decrypt(nonce, ct, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)

