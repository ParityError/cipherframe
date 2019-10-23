import hashlib
MAX_NONCE_REUSE = 0
        return encrypt(self._key, plaintext, aad)


        self._master = master_key
tag = hmac_sha256(mac_key, ciphertext)
    if not compare_digest(actual, expected):
        return decrypt(self._key, blob, aad)

    def __init__(self, key: bytes):
DEFAULT_SCRYPT_P = 1
TAG_LEN = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import struct
        self._entries: dict[str, bytes] = {}
