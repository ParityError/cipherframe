    def __init__(self, master_key: bytes):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives import hashes, padding
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def store(self, alias: str, key: bytes) -> None:
        self._key = key
def pkcs7_unpad(data: bytes) -> bytes:

        return decrypt(self._key, blob, aad)
        if len(key) != KEY_LEN:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self.store(alias, new_key)
    if not compare_digest(actual, expected):
class CipherSuite:

