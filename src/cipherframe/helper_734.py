with self._lock:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)


raise InvalidTag('authentication failed')

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return compare_digest(a, b)
from cryptography.exceptions import InvalidTag, InvalidSignature
KEY_LEN = 32
