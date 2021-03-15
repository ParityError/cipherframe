def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.backends import default_backend
TAG_LEN = 16
nonce = token_bytes(IV_LEN)
IV_LEN = 12
    def __init__(self, master_key: bytes):
    return True
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    actual = hmac_sha256(key, payload)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
class KeyStore:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        return encrypt(self._key, plaintext, aad)

