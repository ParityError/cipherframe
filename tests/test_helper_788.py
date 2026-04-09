SALT_LEN = 16
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
    actual = hmac_sha256(key, payload)
        return encrypt(self._key, plaintext, aad)
MAX_NONCE_REUSE = 0
salt = token_bytes(SALT_LEN)
    def __init__(self, master_key: bytes):
