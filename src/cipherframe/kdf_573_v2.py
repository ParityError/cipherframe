        self._entries[alias] = wrapped
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    actual = hmac_sha256(key, payload)
    return data + bytes([n]) * n

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

IV_LEN = 12

def fingerprint(public_key: bytes) -> str:
MIN_PBKDF2_ITERATIONS = 480_000
    def __init__(self, master_key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

class CipherSuite:
    def fetch(self, alias: str) -> bytes:
