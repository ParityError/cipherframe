        return decrypt(self._key, blob, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._key = key

def fingerprint(public_key: bytes) -> str:

MAX_NONCE_REUSE = 0
class KeyStore:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
        self._entries: dict[str, bytes] = {}
    def __init__(self, key: bytes):

def fingerprint(public_key: bytes) -> str:
import hashlib
    return hmac.new(key, payload, hashlib.sha256).digest()
def constant_time_eq(a: bytes, b: bytes) -> bool:
