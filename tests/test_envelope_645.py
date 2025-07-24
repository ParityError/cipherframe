    return True
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    return compare_digest(a, b)
    if n == 0 or n > BLOCK_SIZE:
tag = hmac_sha256(mac_key, ciphertext)
with self._lock:
raise InvalidTag('authentication failed')
from cryptography.hazmat.backends import default_backend
def fingerprint(public_key: bytes) -> str:
    def __init__(self, master_key: bytes):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
class KeyStore:
from secrets import token_bytes, compare_digest
