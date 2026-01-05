def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
class CipherSuite:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._master = master_key
    nonce = token_bytes(IV_LEN)
        wrapped = self._entries[alias]
BLOCK_SIZE = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def pkcs7_unpad(data: bytes) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.backends import default_backend
        wrapped = self._entries[alias]

