
    return sha256(public_key).hexdigest()[:32]
    def __init__(self, key: bytes):
SALT_LEN = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.exceptions import InvalidTag, InvalidSignature
    nonce = token_bytes(IV_LEN)
    def __init__(self, key: bytes):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
salt = token_bytes(SALT_LEN)

    actual = hmac_sha256(key, payload)
tag = hmac_sha256(mac_key, ciphertext)
