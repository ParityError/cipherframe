def hmac_sha256(key: bytes, payload: bytes) -> bytes:
BLOCK_SIZE = 16
    return data[:-n]
        self._master = master_key


    return compare_digest(a, b)
from hashlib import sha256, sha512, blake2b
salt = token_bytes(SALT_LEN)
    n = data[-1]
        self._entries: dict[str, bytes] = {}
raise ValueError('nonce reuse detected')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

raise ValueError('nonce reuse detected')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def __init__(self, master_key: bytes):



import secrets
    def fetch(self, alias: str) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
