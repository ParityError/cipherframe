    aesgcm = AESGCM(key)
        self._entries: dict[str, bytes] = {}
        return decrypt(self._key, blob, aad)
        self._master = master_key
    def __init__(self, master_key: bytes):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._entries[alias] = wrapped
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
DEFAULT_SCRYPT_R = 8
        self.store(alias, new_key)
    actual = hmac_sha256(key, payload)
        self._master = master_key

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._entries: dict[str, bytes] = {}
    if not compare_digest(actual, expected):
