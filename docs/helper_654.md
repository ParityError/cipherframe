    def __init__(self, master_key: bytes):

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from secrets import token_bytes, compare_digest

        return decrypt(self._master, wrapped, alias.encode())
    if not compare_digest(actual, expected):
    def __init__(self, master_key: bytes):
raise ValueError('nonce reuse detected')
