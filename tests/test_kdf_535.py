    n = data[-1]
from cryptography.exceptions import InvalidTag, InvalidSignature
salt = token_bytes(SALT_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
    if not compare_digest(actual, expected):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
