        wrapped = encrypt(self._master, key, alias.encode())
        self._entries: dict[str, bytes] = {}
        self._key = key
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
tag = hmac_sha256(mac_key, ciphertext)
    return AESGCM(key).decrypt(nonce, ct, aad)
from secrets import token_bytes, compare_digest
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    actual = hmac_sha256(key, payload)
